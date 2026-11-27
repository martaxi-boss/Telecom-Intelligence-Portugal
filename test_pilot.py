import base64,csv,datetime as dt,hashlib,json,os,tempfile,threading,unittest,urllib.request
from urllib.error import HTTPError
from pathlib import Path
import app,intake
TODAY=dt.date(2026,11,27)
TOKEN='a'*43

class Pilot(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name);self.db=self.root/'private.db'
        self.row=app.demo_rows(TODAY)[0]
        prefix='99999999';c=11-sum(int(x)*(9-i) for i,x in enumerate(prefix))%11
        self.row.update(nipc=prefix+str(0 if c>=10 else c),tipo_fonte='fornecedor_licenciado',referencia_fonte='FIXTURE ONLY',referencia_permissao='FIXTURE PERMISSION')
    def put(self,row=None):return app.import_rows(self.db,'real',[row or self.row],TODAY,True,{'permission':'FIXTURE PERMISSION','expires_on':'2026-12-31','batch_sha':'a'*64})
    def test_persistent_opposition(self):
        self.put(dict(self.row,oposicao='sim'));self.put(dict(self.row,oposicao='nao',mensalidade_eur='100'))
        self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'bloqueado')
    def test_opposition_before_import(self):
        app.register_opposition(self.db,'real',self.row['nipc'],'FIXTURE',TODAY);self.put()
        self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'bloqueado')
    def test_dry_run_no_new_opposition(self):
        self.put();app.import_rows(self.db,'real',[dict(self.row,oposicao='sim')],TODAY,False)
        self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'0-30')
    def test_old_opposition_persists(self):
        self.put();self.put(dict(self.row,oposicao='sim',data_verificacao='2026-11-26'))
        self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'bloqueado')
    def test_real_db_permissions(self):
        self.put()
        if os.name=='posix':
            self.assertEqual(self.db.stat().st_mode&0o777,0o600)
            os.chmod(self.db,0o644)
            with self.assertRaises(ValueError):app.db_connect(self.db,'real')
    def test_token_file(self):
        p=self.root/'auth';p.write_text(TOKEN);p.chmod(0o600)
        self.assertEqual(app.read_auth_token(p),TOKEN)
        if os.name=='posix':
            p.chmod(0o644)
            with self.assertRaises(ValueError):app.read_auth_token(p)
        p.chmod(0o600);p.write_text('weak')
        with self.assertRaises(ValueError):app.read_auth_token(p)
    def test_auth_required(self):
        with self.assertRaises(ValueError):app.make_server(self.db,'real',0,TODAY)
    def test_http_private(self):
        self.put();self.put(dict(self.row,ref_contrato='not-eligible',qualidade_data='estimado'))
        srv=app.make_server(self.db,'real',0,TODAY,TOKEN)
        thread=threading.Thread(target=srv.serve_forever,daemon=True);thread.start()
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}));base='http://127.0.0.1:'+str(srv.server_address[1])
        auth={'Authorization':'Basic '+base64.b64encode(('telecom:'+TOKEN).encode()).decode()}
        try:
            for endpoint in ('/','/api/contratos','/export.csv'):
                for headers in ({},{'Authorization':'Basic invalid'}):
                    with self.assertRaises(HTTPError) as ex:opener.open(urllib.request.Request(base+endpoint,headers=headers))
                    self.assertEqual(ex.exception.code,401)
            with opener.open(urllib.request.Request(base+'/api/contratos',headers=auth)) as r:self.assertEqual(len(json.load(r)['registos']),1)
            app.register_opposition(self.db,'real',self.row['nipc'],'FIXTURE',TODAY)
            with opener.open(urllib.request.Request(base+'/api/contratos',headers=auth)) as r:self.assertEqual(json.load(r)['registos'],[])
            with opener.open(urllib.request.Request(base+'/export.csv',headers=auth)) as r:self.assertNotIn(self.row['nipc'],r.read().decode())
        finally:srv.shutdown();srv.server_close();thread.join()
    def batch(self):
        p=self.root/'sample.csv';m=self.root/'manifest.json'
        with p.open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=app.FIELDS,delimiter=';');w.writeheader();w.writerow(self.row)
        data={'csv_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'source':'FIXTURE','permission_reference':'FIXTURE PERMISSION','purpose':intake.PURPOSE,'reviewed_by':'FIXTURE','review_date':TODAY.isoformat(),'expires_on':'2026-12-31','approved':True}
        m.write_text(json.dumps(data));return p,m,data
    def test_batch_review(self):
        p,m,d=self.batch();r,_=intake.review_batch(p,m,TODAY)
        self.assertTrue(r['ready_for_import']);self.assertEqual(r['empresas_unicas'],1);self.assertNotIn(self.row['nipc'],json.dumps(r))
    def test_batch_tampered(self):
        p,m,d=self.batch();p.write_bytes(p.read_bytes()+b'\n')
        with self.assertRaises(ValueError):intake.review_batch(p,m,TODAY)
    def test_batch_not_approved(self):
        p,m,d=self.batch();d['approved']=False;m.write_text(json.dumps(d));self.assertFalse(intake.review_batch(p,m,TODAY)[0]['ready_for_import'])
    def test_batch_expired(self):
        p,m,d=self.batch();d['expires_on']='2026-11-26';m.write_text(json.dumps(d))
        with self.assertRaises(ValueError):intake.review_batch(p,m,TODAY)
    def test_batch_permission_mismatch(self):
        p,m,d=self.batch();d['permission_reference']='DIFFERENT';m.write_text(json.dumps(d));self.assertFalse(intake.review_batch(p,m,TODAY)[0]['ready_for_import'])
    def test_real_cli_gate(self):
        from unittest.mock import patch
        p,m,d=self.batch()
        with patch('sys.argv',['app.py','--mode','real','--db',str(self.db),'import',str(p),'--commit']):
            self.assertEqual(app.main(),1)
        self.assertFalse(self.db.exists())
