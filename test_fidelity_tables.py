"""Synthetic fixtures inspired by publicly described invoice layouts, no real customer data."""
import tempfile,unittest
from pathlib import Path
import documents

PREFIX='DOCUMENTO FICTICIO\nOperadora: NOS\n'
HEAD='Periodo de fidelizacao\nOs encargos sao calculados na data da fatura.\nData fim Valor com IVA\n'
class FidelityTables(unittest.TestCase):
    def extract(self,text):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'fixture.txt';p.write_text(PREFIX+text,encoding='utf-8')
            return documents.extract(p)
    def assert_blocked(self,r):
        self.assertEqual(r['rascunho']['fim_fidelizacao'],'')
        self.assertEqual(r['rascunho']['qualidade_data'],'desconhecido')
        self.assertEqual(r['rascunho']['uso_comercial'],'nao')
        self.assertNotIn('fim_fidelizacao',r['evidencia'])
    def test_two_locations(self):
        r=self.extract(HEAD+'Local 1 04-dez-2026 10,00 EUR\nLocal 2 09-fev-2027 20,00 EUR\n')
        self.assert_blocked(r)
        self.assertEqual([x['fim_fidelizacao'] for x in r['fidelizacoes_por_servico']],['2026-12-04','2027-02-09'])
        self.assertEqual([x['referencia_servico'] for x in r['fidelizacoes_por_servico']],['local 1','local 2'])
        self.assertTrue(all(x['revisao_obrigatoria'] for x in r['fidelizacoes_por_servico']))
    def test_single_candidate_never_autobinds(self):
        r=self.extract(HEAD+'Local A 2027-01-15\n');self.assert_blocked(r)
        self.assertEqual(r['fidelizacoes_por_servico'][0]['fim_fidelizacao'],'2027-01-15')
    def test_equal_dates_two_services(self):
        r=self.extract(HEAD+'Servico A 15/01/2027\nServico B 15/01/2027\n');self.assert_blocked(r)
        self.assertEqual(len(r['fidelizacoes_por_servico']),2)
    def test_not_applicable_not_guessed(self):
        r=self.extract(HEAD+'Local A Nao aplicavel Nao aplicavel\n');self.assert_blocked(r)
        c=r['fidelizacoes_por_servico'][0];self.assertEqual(c['estado'],'nao_aplicavel');self.assertEqual(c['fim_fidelizacao'],'')
    def test_bad_date(self):
        r=self.extract(HEAD+'Local A 31-fev-2027\n');self.assert_blocked(r)
        self.assertEqual(r['fidelizacoes_por_servico'][0]['estado'],'data_invalida')
    def test_no_header_context(self):
        r=self.extract('Periodo de faturacao\nData fim Valor com IVA\nLocal A 15/01/2027\n')
        self.assert_blocked(r);self.assertEqual(r['fidelizacoes_por_servico'],[])
    def test_unrelated_notice(self):
        r=self.extract('O contrato renova-se mensalmente a partir de 15/01/2027.\nData limite de pagamento: 12/01/2027\n')
        self.assert_blocked(r);self.assertEqual(r['fidelizacoes_por_servico'],[])
    def test_mixed_scalar_and_table(self):
        r=self.extract('Fim da fidelizacao: 15/01/2027\nEncargos de cancelamento: 42,00 EUR\n'+HEAD+'Local A 2027-03-19\n')
        self.assert_blocked(r);self.assertEqual(r['rascunho']['encargo_eur'],'');self.assertEqual(r['fidelizacoes_por_servico'][0]['fim_fidelizacao'],'2027-03-19')
    def test_split_header(self):
        r=self.extract('Periodo de fidelizacao\nData fim\nValor com IVA\nContrato X 2027-01-15\n')
        self.assert_blocked(r);self.assertEqual(len(r['fidelizacoes_por_servico']),1)
    def test_unrecognized_row_keeps_review(self):
        r=self.extract(HEAD+'2027-01-15 20,00 EUR\n')
        self.assert_blocked(r);self.assertEqual(r['fidelizacoes_por_servico'],[]);self.assertTrue(r['avisos'])
    def test_page_boundary(self):
        found,rows=documents.fidelity_tables([(1,'Periodo de fidelizacao'),(1,'Data fim'),(2,'Local A 2027-01-15')])
        self.assertTrue(found);self.assertEqual(rows,[])
    def test_normal_scalar_unaffected(self):
        r=self.extract('Fim da fidelizacao: 15/01/2027\n')
        self.assertEqual(r['rascunho']['fim_fidelizacao'],'2027-01-15');self.assertEqual(r['fidelizacoes_por_servico'],[])
