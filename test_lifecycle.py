import datetime as dt,os,tempfile,unittest,sqlite3
from pathlib import Path
import app,operations
TODAY=dt.date(2026,11,27)
class Lifecycle(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name);self.db=self.p/'data.db'
        self.row=app.demo_rows(TODAY)[0];prefix='99999999';c=11-sum(int(x)*(9-i) for i,x in enumerate(prefix))%11
        self.row.update(nipc=prefix+str(0 if c>=10 else c),tipo_fonte='fornecedor_licenciado',referencia_fonte='FIXTURE ONLY',referencia_permissao='FIXTURE')
        self.grant={'permission':'FIXTURE','expires_on':'2026-11-28','batch_sha':'b'*64}
    def put(self):return app.import_rows(self.db,'real',[self.row],TODAY,True,self.grant)
    def test_requires_grant(self):
        with self.assertRaises(ValueError):app.import_rows(self.db,'real',[self.row],TODAY,True)
    def test_expiry(self):
        self.put();self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'0-30')
        self.assertNotEqual(app.list_rows(self.db,'real',dt.date(2026,11,28))[0]['janela'],'bloqueado')
        self.assertEqual(app.list_rows(self.db,'real',dt.date(2026,11,29))[0]['janela'],'bloqueado')
    def test_revocation(self):
        self.put();operations.revoke(self.db,'FIXTURE',TODAY)
        self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'bloqueado')
        with self.assertRaises(ValueError):self.put()
    def test_old_legacy_blocked(self):
        c=app.db_connect(self.db,'real')
        with c:c.execute('INSERT INTO contratos ('+','.join(app.FIELDS)+') VALUES ('+','.join('?' for _ in app.FIELDS)+')',[app.validate(self.row,'real',TODAY)[k] for k in app.FIELDS])
        c.close();self.assertEqual(app.list_rows(self.db,'real',TODAY)[0]['janela'],'bloqueado')
    def test_purge_preserves_opposition_and_revoke(self):
        self.put();app.register_opposition(self.db,'real',self.row['nipc'],'FIXTURE',TODAY);operations.revoke(self.db,'FIXTURE',TODAY)
        self.assertEqual(operations.purge(self.db,TODAY),1);self.assertEqual(app.list_rows(self.db,'real',TODAY),[])
        c=app.db_connect(self.db,'real');self.assertEqual(c.execute('SELECT COUNT(*) FROM oposicoes').fetchone()[0],1);self.assertEqual(c.execute('SELECT COUNT(*) FROM revoked').fetchone()[0],1);c.close()
    def test_audit_no_record_details(self):
        self.put();c=app.db_connect(self.db,'real');rows=[tuple(r) for r in c.execute('SELECT * FROM audit')];c.close()
        self.assertTrue(rows);self.assertNotIn(self.row['nipc'],repr(rows));self.assertNotIn(self.row['empresa'],repr(rows))
    def test_backup_restore_and_tamper(self):
        self.put();operations.revoke(self.db,'FIXTURE',TODAY)
        key=self.p/'key';operations.write_new(key,b'k'*32)
        encrypted=self.p/'backup.enc';restored=self.p/'restore.db'
        operations.backup(self.db,encrypted,key)
        self.assertNotIn(self.row['nipc'].encode(),encrypted.read_bytes())
        result=operations.restore_check(encrypted,restored,key)
        self.assertEqual(result['counts']['revoked'],1);self.assertEqual(result['integrity'],'ok')
        self.assertEqual(app.list_rows(restored,'real',TODAY)[0]['janela'],'bloqueado')
        with self.assertRaises(FileExistsError):operations.restore_check(encrypted,restored,key)
        bad=self.p/'bad';blob=bytearray(encrypted.read_bytes());blob[-1]^=1;bad.write_bytes(blob)
        with self.assertRaises(ValueError):operations.restore_check(bad,self.p/'bad.db',key)
        self.assertFalse((self.p/'bad.db').exists())
    def test_backup_wrong_key(self):
        self.put();a=self.p/'key';b=self.p/'wrong';operations.write_new(a,b'k'*32);operations.write_new(b,b'j'*32);enc=self.p/'backup.enc';operations.backup(self.db,enc,a)
        with self.assertRaises(ValueError):operations.restore_check(enc,self.p/'wrong.db',b)
    def test_backup_permissions(self):
        a=self.p/'key';operations.write_new(a,b'k'*32)
        if os.name=='posix':
            a.chmod(0o644)
            with self.assertRaises(ValueError):operations.read_key(a)
