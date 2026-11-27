import csv
import datetime as dt
import io
import json
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path
from urllib.error import HTTPError
import app

TODAY=dt.date(2026,11,27)

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.db=Path(self.tmp.name)/'test.sqlite3'
        self.row=app.demo_rows(TODAY)[0]
    def valid(self,**changes):return app.validate(dict(self.row,**changes),'demo',TODAY)
    def test_demo_100(self):
        result=app.import_rows(self.db,'demo',app.demo_rows(TODAY),TODAY,True)
        self.assertEqual(result['gravados'],100);self.assertEqual(result['erros'],[])
        rows=app.list_rows(self.db,'demo',TODAY)
        self.assertEqual(len(rows),100)
        self.assertEqual({s:sum(r['dimensao']==s for r in rows) for s in app.SIZES},{'micro':40,'pequena':30,'media':20,'grande':10,'desconhecida':0})
        self.assertEqual({k:sum(r['janela']==k for r in rows) for k in app.WINDOWS},{'0-30':20,'31-60':25,'61-90':15,'90+':15,'passado':5,'sem_data':5,'por_confirmar':5,'desatualizado':5,'bloqueado':5})
    def test_boundaries(self):
        for n,b in [(-1,'passado'),(0,'0-30'),(30,'0-30'),(31,'31-60'),(60,'31-60'),(61,'61-90'),(90,'61-90'),(91,'90+')]:
            with self.subTest(n=n):
                row=self.valid(fim_fidelizacao=(TODAY+dt.timedelta(days=n)).isoformat())
                self.assertEqual(app.classify(row,TODAY),(b,n))
    def test_unknown(self):self.assertEqual(app.classify(self.valid(fim_fidelizacao='',qualidade_data='desconhecido'),TODAY),('sem_data',None))
    def test_estimate_excluded(self):self.assertEqual(app.classify(self.valid(qualidade_data='estimado'),TODAY)[0],'por_confirmar')
    def test_permission(self):
        self.assertEqual(app.classify(self.valid(uso_comercial='nao'),TODAY)[0],'bloqueado')
        self.assertEqual(app.classify(self.valid(oposicao='sim'),TODAY)[0],'bloqueado')
        self.assertEqual(app.classify(self.valid(oposicao='desconhecida'),TODAY)[0],'bloqueado')
        with self.assertRaises(ValueError):self.valid(referencia_permissao='')
    def test_freshness(self):
        self.assertEqual(app.classify(self.valid(data_verificacao=(TODAY-dt.timedelta(days=91)).isoformat()),TODAY)[0],'desatualizado')
        self.assertEqual(app.classify(self.valid(data_verificacao=(TODAY-dt.timedelta(days=90)).isoformat()),TODAY)[0],'0-30')
    def test_date_validation(self):
        for changes in [{'fim_fidelizacao':'2026-02-31'},{'inicio_fidelizacao':'2027-01-01'},{'data_verificacao':'2026-11-28'},{'encargo_eur':'10','data_encargo':''},{'qualidade_data':'desconhecido'},{'fim_fidelizacao':''}]:
            with self.subTest(changes=changes),self.assertRaises(ValueError):self.valid(**changes)
    def test_pt_formats(self):
        self.assertEqual(app.money('1.234,56 EUR'),'1234.56');self.assertEqual(app.iso('15/01/2027'),'2027-01-15');self.assertEqual(app.operator('ZON'),'NOS')
        for val in ('-10','NaN','Infinity','1.235','99999999999'):
            with self.subTest(val=val),self.assertRaises(ValueError):app.money(val)
    def test_modes(self):
        with self.assertRaises(ValueError):app.validate(self.row,'real',TODAY)
        app.import_rows(self.db,'demo',[self.row],TODAY,True)
        with self.assertRaises(ValueError):app.db_connect(self.db,'real')
    def test_atomic_import(self):
        r=app.import_rows(self.db,'demo',[self.row,dict(self.row,nipc='DEMO002',fim_fidelizacao='bad')],TODAY,True)
        self.assertEqual(r['gravados'],0);self.assertEqual(len(r['erros']),1);self.assertEqual(len(app.list_rows(self.db,'demo',TODAY)),0)
    def test_dry_run(self):
        self.assertEqual(app.import_rows(self.db,'demo',[self.row],TODAY)['validos'],1);self.assertEqual(len(app.list_rows(self.db,'demo',TODAY)),0)
    def test_idempotent(self):
        app.import_rows(self.db,'demo',[self.row],TODAY,True)
        self.assertEqual(app.import_rows(self.db,'demo',[self.row],TODAY,True)['ignorados'],1)
        self.assertEqual(app.import_rows(self.db,'demo',[dict(self.row,data_verificacao='2026-11-26')],TODAY,True)['ignorados'],1)
        self.assertEqual(len(app.list_rows(self.db,'demo',TODAY)),1)
    def test_duplicate_batch(self):self.assertEqual(len(app.import_rows(self.db,'demo',[self.row,self.row],TODAY,True)['erros']),1)
    def test_multiple_contracts(self):
        app.import_rows(self.db,'demo',[self.row,dict(self.row,ref_contrato='demo-2',operadora='NOS')],TODAY,True)
        self.assertEqual(len(app.list_rows(self.db,'demo',TODAY)),2)
    def test_filters(self):
        app.import_rows(self.db,'demo',app.demo_rows(TODAY),TODAY,True)
        self.assertEqual(len(app.list_rows(self.db,'demo',TODAY,{'operadora':'MEO','dimensao':'micro'})),8)
        self.assertEqual(len(app.list_rows(self.db,'demo',TODAY,{'q':'Empresa ficticia 001'})),1)
    def test_csv_import_export(self):
        path=Path(self.tmp.name)/'input.csv'
        with path.open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=app.FIELDS,delimiter=';');w.writeheader();w.writerow(self.row)
        app.import_rows(self.db,'demo',app.read_csv(path),TODAY,True)
        out=app.export(app.list_rows(self.db,'demo',TODAY));self.assertEqual(len(list(csv.DictReader(io.StringIO(out.lstrip('\ufeff')),delimiter=';'))),1)
    def test_safe_csv_html(self):
        row=dict(self.row,empresa='=1+1<script>');app.import_rows(self.db,'demo',[row],TODAY,True);rows=app.list_rows(self.db,'demo',TODAY)
        self.assertIn("'=1+1<script>",app.export(rows));self.assertNotIn('<script>',app.page(rows,'demo',TODAY,{}));self.assertIn('&lt;script&gt;',app.page(rows,'demo',TODAY,{}))
    def test_extract(self):
        r=app.extract_draft('Operadora: NOS\nMensalidade: 125,00 EUR\nFim da fidelizacao: 15/01/2027\nData limite de pagamento: 15/12/2026')
        self.assertEqual(r['rascunho']['fim_fidelizacao'],'2027-01-15');self.assertEqual(r['rascunho']['mensalidade_eur'],'125.00');self.assertEqual(r['rascunho']['uso_comercial'],'nao');self.assertEqual(r['rascunho']['qualidade_data'],'declarado');self.assertEqual(len(r['evidencia']),3)
    def test_extract_conflict(self):
        with self.assertRaises(ValueError):app.extract_draft('Operadora: NOS\nOperador atual: MEO')
    def test_real_path_synthetic_fixture(self):
        # Artificial checksum-valid number for isolated tests only; no registry lookup.
        prefix='99999999';c=11-sum(int(x)*(9-i) for i,x in enumerate(prefix))%11
        r=dict(self.row,nipc=prefix+str(0 if c>=10 else c),tipo_fonte='fornecedor_licenciado',referencia_fonte='TESTE FICTICIO',referencia_permissao='TESTE FICTICIO')
        self.assertTrue(app.nipc_ok(r['nipc']))
        self.assertEqual(app.import_rows(self.db,'real',[r],TODAY,True,{'permission':'TESTE FICTICIO','expires_on':'2026-12-31','batch_sha':'a'*64})['gravados'],1)
        self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'0-30')
        with self.assertRaises(ValueError):app.validate(dict(r,nipc=r['nipc'][:-1]+str((int(r['nipc'][-1])+1)%10)),'real',TODAY)
    def test_company_opposition(self):
        app.import_rows(self.db,'demo',[self.row,dict(self.row,ref_contrato='demo-2',oposicao='sim')],TODAY,True)
        rows=app.list_rows(self.db,'demo',TODAY)
        self.assertTrue(all(r['janela']=='bloqueado' for r in rows))
        self.assertEqual(len(list(csv.DictReader(io.StringIO(app.export(rows).lstrip('\ufeff')),delimiter=';'))),0)
    def test_http(self):
        app.import_rows(self.db,'demo',app.demo_rows(TODAY),TODAY,True)
        srv=app.make_server(self.db,'demo',0,TODAY);thread=threading.Thread(target=srv.serve_forever,daemon=True);thread.start()
        base='http://127.0.0.1:'+str(srv.server_address[1]);opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            with opener.open(base+'/?janela=0-30') as r:
                self.assertEqual(r.status,200);self.assertIn('20 registos',r.read().decode());self.assertEqual(r.headers['Cache-Control'],'no-store')
            with opener.open(base+'/api/contratos?operadora=MEO') as r:self.assertEqual(len(json.load(r)['registos']),20)
            with opener.open(base+'/export.csv?dimensao=micro') as r:self.assertEqual(len(list(csv.DictReader(io.StringIO(r.read().decode('utf-8-sig')),delimiter=';'))),38)
            with self.assertRaises(HTTPError) as ex:opener.open(urllib.request.Request(base+'/',headers={'Host':'external.example'}))
            self.assertEqual(ex.exception.code,403)
        finally:srv.shutdown();srv.server_close();thread.join()

if __name__=='__main__':unittest.main(verbosity=2)
