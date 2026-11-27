import datetime as dt
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import app
import documents

TEXT='''DOCUMENTO FICTICIO - NAO E UMA FATURA REAL
Empresa: Restaurante Exemplo, Lda.
NIPC: DEMO123
Operadora: NOS
Servicos contratados: Fibra + 4 cartoes moveis
Mensalidade: 125,00 EUR
Inicio da fidelizacao: 15/01/2025
Fim da fidelizacao: 15/01/2027
Encargos de cancelamento: 45,00 EUR
Data do encargo: 27/11/2026
Data limite de pagamento: 15/12/2026
Total a pagar: 222,00 EUR
'''
TODAY=dt.date(2026,11,27)

class Documents(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)
        self.txt=self.path/'fixture.txt';self.txt.write_text(TEXT,encoding='utf-8')
    def pdf(self, path, text=TEXT, scan=False):
        c=canvas.Canvas(str(path),pagesize=(595,842))
        if scan:
            c.drawImage(ImageReader(self.image()),25,330,width=545,height=440)
        else:
            c.setFont('Helvetica',12)
            for i,line in enumerate(text.splitlines()):c.drawString(40,790-19*i,line)
        c.showPage();c.save()
        return path
    def image(self):
        img=Image.new('RGB',(1400,1130),'white');d=ImageDraw.Draw(img)
        font=ImageFont.truetype('DejaVuSans.ttf',35)
        for i,line in enumerate(TEXT.splitlines()):d.text((55,55+i*67),line,font=font,fill='black')
        return img
    def verify_fields(self, r):
        a=r['rascunho']; self.assertEqual(a['operadora'],'NOS');self.assertEqual(a['fim_fidelizacao'],'2027-01-15');self.assertEqual(a['mensalidade_eur'],'125.00');self.assertEqual(a['encargo_eur'],'45.00');self.assertEqual(a['data_encargo'],'2026-11-27');self.assertEqual(a['uso_comercial'],'nao');self.assertEqual(a['qualidade_data'],'declarado');self.assertEqual(a['oposicao'],'desconhecida')
    def test_text(self):self.verify_fields(documents.extract(self.txt))
    def test_pdf_text(self):
        r=documents.extract(self.pdf(self.path/'fatura.pdf'));self.verify_fields(r);self.assertEqual(r['origem']['metodos'],['pdf_texto'])
    def test_png_ocr(self):
        p=self.path/'fatura.png';self.image().save(p);r=documents.extract(p);self.verify_fields(r);self.assertEqual(r['origem']['metodos'],['ocr_portugues'])
    def test_jpeg_ocr(self):
        p=self.path/'fatura.jpg';self.image().save(p,quality=88);self.verify_fields(documents.extract(p))
    def test_scanned_pdf(self):
        r=documents.extract(self.pdf(self.path/'scan.pdf',scan=True));self.verify_fields(r);self.assertEqual(r['origem']['metodos'],['ocr_portugues'])
    def test_due_date_and_total_not_used(self):
        self.txt.write_text('Data limite de pagamento: 10/12/2026\nTotal a pagar: 99 EUR\nFim do contrato: 15/01/2027');r=documents.extract(self.txt)['rascunho'];self.assertEqual(r['fim_fidelizacao'],'');self.assertEqual(r['mensalidade_eur'],'');self.assertEqual(r['qualidade_data'],'desconhecido')
    def test_conflict(self):
        self.txt.write_text(TEXT+'\nFim da fidelizacao: 15/02/2027\n');r=documents.extract(self.txt);self.assertEqual(r['rascunho']['fim_fidelizacao'],'');self.assertNotIn('fim_fidelizacao',r['evidencia']);self.assertTrue(r['avisos'])
    def test_bad_date(self):
        self.txt.write_text('Fim da fidelizacao: 31/02/2027');r=documents.extract(self.txt);self.assertEqual(r['rascunho']['fim_fidelizacao'],'');self.assertTrue(r['avisos'])
    def test_undated_charge(self):
        self.txt.write_text('Encargos de cancelamento: 45,00 EUR');r=documents.extract(self.txt);self.assertEqual(r['rascunho']['encargo_eur'],'45.00');self.assertTrue(r['avisos'])
    def test_unsupported(self):
        p=self.path/'file.exe';p.write_bytes(b'foo');self.assertRaises(ValueError,documents.extract,p)
    def test_encrypted_pdf(self):
        from pypdf import PdfReader, PdfWriter
        p=self.pdf(self.path/'original.pdf');w=PdfWriter();w.append(p);w.encrypt('test-password');dest=self.path/'protected.pdf';w.write(dest);self.assertRaises(ValueError,documents.extract,dest)
    def test_ai_mock_evidence(self):
        # Mock verifies protocol/guard logic, not the performance of a real model.
        def fake(lines,model):return {'candidatos':[{'campo':'fim_fidelizacao','linha':8,'valor':'15/01/2027'},{'campo':'fim_fidelizacao','linha':8,'valor':'20/01/2027'},{'campo':'mensalidade_eur','linha':9999,'valor':'999 EUR'}]}
        r=documents.extract(self.txt,'local-test',fake);self.assertEqual(len(r['sugestoes_ia']),1);self.assertEqual(r['sugestoes_ia'][0]['estado'],'revisao_humana_obrigatoria');self.assertEqual(r['rascunho']['qualidade_data'],'declarado')
    def test_ai_cannot_populate_draft(self):
        self.txt.write_text('A permanencia contratual acaba a 15/01/2027.');r=documents.extract(self.txt,'local-test',lambda *_:{'candidatos':[{'campo':'fim_fidelizacao','linha':1,'valor':'15/01/2027'}]});self.assertEqual(r['rascunho']['fim_fidelizacao'],'');self.assertEqual(len(r['sugestoes_ia']),1)
    def test_ai_failure(self):
        def fail(*_):raise ValueError('Modelo indisponivel')
        r=documents.extract(self.txt,'local-test',fail);self.verify_fields(r);self.assertEqual(r['ia_semantica'],'indisponivel')
    def test_pdf_evidence(self):
        r=documents.extract(self.pdf(self.path/'fatura.pdf'));self.assertEqual(r['evidencia']['fim_fidelizacao']['pagina'],1);self.assertEqual(len(r['origem']['sha256']),64)
    def test_cli_export_review_and_import(self):
        csv_path=self.path/'draft.csv';db=self.path/'demo.db';app_path=Path(app.__file__)
        p=subprocess.run([sys.executable,str(app_path),'extract',str(self.txt),'--csv-rascunho',str(csv_path)],capture_output=True,check=True,text=True);self.verify_fields(json.loads(p.stdout));draft=app.read_csv(csv_path)[0]
        self.assertEqual(app.import_rows(db,'demo',[draft],TODAY,True)['gravados'],0)
        draft.update(tipo_fonte='demo',ref_contrato='fixture-1',data_verificacao=TODAY.isoformat(),qualidade_data='confirmado',uso_comercial='sim',referencia_permissao='SIMULACAO',oposicao='nao')
        self.assertEqual(app.import_rows(db,'demo',[draft],TODAY,True)['gravados'],1);self.assertEqual(app.list_rows(db,'demo',TODAY)[0]['janela'],'31-60')
    def test_pdf_multiple_pages(self):
        p=self.path/'multi.pdf';c=canvas.Canvas(str(p));c.drawString(30,750,'DOCUMENTO FICTICIO: a pagina de pagamento nao identifica a data de fidelizacao.');c.showPage();
        for i,line in enumerate(TEXT.splitlines()):c.drawString(30,750-i*19,line)
        c.showPage();c.save();r=documents.extract(p);self.verify_fields(r);self.assertEqual(r['evidencia']['fim_fidelizacao']['pagina'],2)

if __name__=='__main__':unittest.main(verbosity=2)
