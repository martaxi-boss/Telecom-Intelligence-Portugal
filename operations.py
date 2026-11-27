"""Private pilot maintenance. Never overwrite an existing DB or restore straight to production."""
import argparse,datetime as dt,hashlib,json,os,secrets,sqlite3,stat
from pathlib import Path
import app

MAGIC=b'TIP-BACKUP-01\x00'
MAX_DB=64*1024*1024

def revoke(path,permission,today):
    if not permission.strip() or len(permission)>500:raise ValueError('Referencia invalida')
    con=app.db_connect(path,'real')
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            con.execute('INSERT OR IGNORE INTO revoked VALUES (?,?)',(permission,today.isoformat()))
            app.audit(con,'revoke',1,hashlib.sha256(permission.encode()).hexdigest())
    finally:con.close()

def purge(path,today):
    con=app.db_connect(path,'real')
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            con.execute('PRAGMA secure_delete=ON')
            # Keep durable opposition and revocation registers; remove only expired/revoked/unreviewed records.
            cur=con.execute("""DELETE FROM contratos WHERE NOT EXISTS
            (SELECT 1 FROM grants g WHERE g.nipc=contratos.nipc AND g.ref_contrato=contratos.ref_contrato
            AND g.permission=contratos.referencia_permissao AND g.expires_on>=?
            AND g.permission NOT IN (SELECT permission FROM revoked))""",(today.isoformat(),))
            n=cur.rowcount
            con.execute('DELETE FROM grants WHERE NOT EXISTS (SELECT 1 FROM contratos c WHERE c.nipc=grants.nipc AND c.ref_contrato=grants.ref_contrato)')
            app.audit(con,'purge',n)
        return n
    finally:con.close()

def read_key(path):
    fd=os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0))
    with os.fdopen(fd,'rb') as f:
        s=os.fstat(f.fileno())
        if not stat.S_ISREG(s.st_mode) or (os.name=='posix' and (s.st_uid!=os.geteuid() or s.st_mode&0o077)):raise ValueError('Chave deve ser privada')
        key=f.read(33)
    if len(key)!=32:raise ValueError('Chave AES-256 invalida')
    return key

def write_new(path,content):
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(content);f.flush();os.fsync(f.fileno())
    except BaseException:
        Path(path).unlink(missing_ok=True);raise

def backup(path,dest,key_file):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    key=read_key(key_file)
    if not Path(path).is_file() or Path(path).stat().st_size>MAX_DB:raise ValueError('Base ausente ou superior ao limite do piloto')
    con=app.db_connect(path,'real');mem=sqlite3.connect(':memory:')
    try:
        with con:app.audit(con,'backup',0)
        con.backup(mem);blob=mem.serialize()
        if len(blob)>MAX_DB:raise ValueError('Base superior ao limite do piloto')
        nonce=secrets.token_bytes(12);encrypted=MAGIC+nonce+AESGCM(key).encrypt(nonce,blob,MAGIC)
        write_new(dest,encrypted)
        return {'bytes':len(encrypted),'sha256':hashlib.sha256(encrypted).hexdigest()}
    finally:mem.close();con.close()

def restore_check(source,dest,key_file):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.exceptions import InvalidTag
    key=read_key(key_file)
    with Path(source).open('rb') as f:raw=f.read(MAX_DB+len(MAGIC)+29)
    if not raw.startswith(MAGIC) or len(raw)>MAX_DB+len(MAGIC)+28:raise ValueError('Formato ou tamanho de backup invalido')
    n=len(MAGIC)
    try:blob=AESGCM(key).decrypt(raw[n:n+12],raw[n+12:],MAGIC)
    except InvalidTag as e:raise ValueError('Backup adulterado ou chave errada') from e
    mem=sqlite3.connect(':memory:')
    try:
        mem.deserialize(blob)
        if mem.execute('PRAGMA integrity_check').fetchone()[0]!='ok' or mem.execute("SELECT value FROM meta WHERE key='mode'").fetchone()!=('real',):
            raise ValueError('Base restaurada invalida')
        counts={t:mem.execute('SELECT COUNT(*) FROM '+t).fetchone()[0] for t in ('contratos','grants','oposicoes','revoked','audit')}
        write_new(dest,blob)
        return {'integrity':'ok','counts':counts,'staged_only':True}
    finally:mem.close()

def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    r=sub.add_parser('revoke');r.add_argument('db');r.add_argument('--permission',required=True)
    q=sub.add_parser('purge');q.add_argument('db')
    b=sub.add_parser('backup');b.add_argument('db');b.add_argument('dest');b.add_argument('--key-file',required=True)
    c=sub.add_parser('restore-check');c.add_argument('source');c.add_argument('dest');c.add_argument('--key-file',required=True)
    k=sub.add_parser('generate-key');k.add_argument('dest')
    a=p.parse_args()
    try:
        if a.command=='revoke':revoke(a.db,a.permission,dt.date.today());result={'revoked':True}
        elif a.command=='purge':result={'removed':purge(a.db,dt.date.today())}
        elif a.command=='backup':result=backup(a.db,a.dest,a.key_file)
        elif a.command=='restore-check':result=restore_check(a.source,a.dest,a.key_file)
        else:write_new(a.dest,secrets.token_bytes(32));result={'key_created':True}
        print(json.dumps(result));return 0
    except (ValueError,OSError,sqlite3.Error,ImportError) as e:print(json.dumps({'error':str(e)}));return 1
if __name__=='__main__':raise SystemExit(main())
