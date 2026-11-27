#!/usr/bin/env python3
"""Telecom Intelligence Portugal: prototipo local, Python 3.10+, sem dependencias."""
import argparse
import base64
import hmac
import hashlib
import os
import stat
import csv
import datetime as dt
import html
import io
import json
import re
import sqlite3
import sys
import unicodedata
from decimal import Decimal, InvalidOperation
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit, urlencode

ROOT = Path(__file__).resolve().parent
FIELDS = ['empresa','nipc','contacto_comercial','localidade','dimensao','ref_contrato','operadora','servicos','mensalidade_eur','iva','inicio_fidelizacao','fim_fidelizacao','encargo_eur','data_encargo','qualidade_data','tipo_fonte','referencia_fonte','data_verificacao','uso_comercial','referencia_permissao','oposicao']
SIZES = ('micro','pequena','media','grande','desconhecida')
QUALITY = ('confirmado','declarado','estimado','desconhecido')
SOURCE = ('fornecedor_licenciado','titular_autorizado','parceiro_autorizado','publicacao_empresarial','demo')
WINDOWS = ('0-30','31-60','61-90','90+','passado','sem_data','por_confirmar','desatualizado','bloqueado')
MAX_AGE = 90


def norm(value):
    return ''.join(c for c in unicodedata.normalize('NFKD',str(value)) if not unicodedata.combining(c)).casefold().strip()


def day(value):
    value = str(value).strip()
    if not value:
        return None
    for fmt in ('%Y-%m-%d','%d/%m/%Y'):
        try: return dt.datetime.strptime(value,fmt).date()
        except ValueError: pass
    raise ValueError(f'Data invalida: {value!r} (AAAA-MM-DD ou DD/MM/AAAA)')


def iso(value):
    d=day(value)
    return d.isoformat() if d else ''


def money(value):
    v = str(value).strip().replace('EUR','').replace('\u20ac','').replace('\u00a0','').replace(' ','')
    if not v: return ''
    if ',' in v:
        if not re.fullmatch(r'(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+),[0-9]{1,2}',v): raise ValueError('Montante invalido')
        v = v.replace('.','').replace(',','.')
    if not re.fullmatch(r'[0-9]+(?:\.[0-9]{1,2})?',v): raise ValueError('Montante invalido')
    try:
        d=Decimal(v)
        if not d.is_finite() or d<0 or d>Decimal('1000000000') or d != d.quantize(Decimal('.01')): raise ValueError('Montante invalido (maximo 2 casas decimais)')
        return str(d.quantize(Decimal('.01')))
    except InvalidOperation as e: raise ValueError('Montante invalido') from e


def nipc_ok(n):
    if not re.fullmatch(r'[0-9]{9}',n): return False
    check=11-sum(int(x)*(9-i) for i,x in enumerate(n[:8]))%11
    return int(n[-1])==(0 if check>=10 else check) and n!='000000000'


def operator(v):
    n=norm(v)
    if n in ('','desconhecida','desconhecido','unknown'): return ''
    return {'meo':'MEO','nos':'NOS','zon':'NOS','vodafone':'Vodafone','digi':'DIGI','nowo':'NOWO'}.get(n,v.strip())


def validate(raw, mode, today):
    # The source and permission references are declarations by the importer, not independent proof.
    row = {k:str(raw.get(k) or '').strip() for k in FIELDS}
    for k in FIELDS:
        if len(row[k])>1000: raise ValueError(f'Campo demasiado longo: {k}')
    for k in ('empresa','nipc','ref_contrato','tipo_fonte','referencia_fonte','data_verificacao'):
        if not row[k]: raise ValueError(f'Campo obrigatorio: {k}')
    if mode=='demo':
        if row['tipo_fonte']!='demo' or not re.fullmatch(r'DEMO\d+',row['nipc']): raise ValueError('Base demo: apenas registos ficticios DEMO')
    else:
        if norm(row['tipo_fonte'])=='demo' or not nipc_ok(row['nipc']): raise ValueError('Base real: NIPC valido obrigatorio; dados demo proibidos')
    for k,options in [('dimensao',SIZES),('qualidade_data',QUALITY),('tipo_fonte',SOURCE),('iva',('incluido','excluido','desconhecido')),('uso_comercial',('sim','nao')),('oposicao',('sim','nao','desconhecida'))]:
        default={'dimensao':'desconhecida','qualidade_data':'desconhecido','iva':'desconhecido','uso_comercial':'nao','oposicao':'desconhecida'}.get(k,'')
        row[k]=norm(row[k] or default)
        if row[k] not in options: raise ValueError(f'{k}: use {", ".join(options)}')
    if mode=='real' and row['tipo_fonte']=='demo': raise ValueError('Demo nao permitido')
    if row['uso_comercial']=='sim' and not row['referencia_permissao']: raise ValueError('Referencia da permissao/licenca obrigatoria')
    for k in ('inicio_fidelizacao','fim_fidelizacao','data_encargo','data_verificacao'): row[k]=iso(row[k])
    for k in ('mensalidade_eur','encargo_eur'): row[k]=money(row[k])
    if row['data_verificacao']>today.isoformat(): raise ValueError('Verificacao no futuro')
    if row['data_encargo'] and row['data_encargo']>today.isoformat(): raise ValueError('Encargo no futuro')
    if row['inicio_fidelizacao'] and row['fim_fidelizacao'] and row['inicio_fidelizacao']>row['fim_fidelizacao']: raise ValueError('Inicio posterior ao fim')
    if row['encargo_eur'] and not row['data_encargo']: raise ValueError('Encargo exige data de referencia')
    if row['qualidade_data']=='desconhecido' and row['fim_fidelizacao']: raise ValueError('Data desconhecida deve ficar vazia')
    if row['qualidade_data']!='desconhecido' and not row['fim_fidelizacao']: raise ValueError('Qualidade da data exige data de fim')
    row['operadora']=operator(row['operadora'])
    if row['qualidade_data']=='confirmado' and not row['operadora']: raise ValueError('Data confirmada exige operadora')
    return row


def db_connect(path,mode):
    if mode=='real' and os.name=='posix':
        try:
            fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        except FileExistsError:
            info=os.lstat(path)
            if not stat.S_ISREG(info.st_mode) or info.st_uid!=os.geteuid() or info.st_mode&0o077:
                raise ValueError('Base real deve ser ficheiro privado 0600 do utilizador atual')
        else: os.close(fd)
    con=sqlite3.connect(path,timeout=10)
    con.row_factory=sqlite3.Row
    try:
        with con:
            con.execute('CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
            con.execute('INSERT OR IGNORE INTO meta VALUES (?,?)',('mode',mode))
            if con.execute('SELECT value FROM meta WHERE key="mode"').fetchone()[0]!=mode: raise ValueError('Nao e permitido misturar bases demo e reais')
            cols=','.join(f'{k} TEXT NOT NULL' for k in FIELDS)
            con.execute(f'CREATE TABLE IF NOT EXISTS contratos ({cols}, PRIMARY KEY(nipc,ref_contrato))')
            con.execute('CREATE TABLE IF NOT EXISTS oposicoes (nipc TEXT PRIMARY KEY, referencia TEXT NOT NULL, data TEXT NOT NULL)')
            con.execute('CREATE TABLE IF NOT EXISTS grants (nipc TEXT NOT NULL, ref_contrato TEXT NOT NULL, permission TEXT NOT NULL, expires_on TEXT NOT NULL, batch_sha TEXT NOT NULL, PRIMARY KEY(nipc,ref_contrato))')
            con.execute('CREATE TABLE IF NOT EXISTS revoked (permission TEXT PRIMARY KEY, revoked_on TEXT NOT NULL)')
            con.execute('CREATE TABLE IF NOT EXISTS audit (id INTEGER PRIMARY KEY, utc TEXT NOT NULL, action TEXT NOT NULL, count INTEGER NOT NULL, digest TEXT NOT NULL)')
            con.execute("INSERT OR IGNORE INTO oposicoes SELECT nipc,'migracao-oposicao',MAX(data_verificacao) FROM contratos WHERE oposicao='sim' GROUP BY nipc")
    except Exception:
        con.close(); raise
    return con


def audit(con,action,count,digest=''):
    con.execute('INSERT INTO audit(utc,action,count,digest) VALUES (?,?,?,?)',(dt.datetime.now(dt.timezone.utc).isoformat(),action,count,digest))


def check_grant(grant,today):
    if not isinstance(grant,dict) or set(grant)!={'permission','expires_on','batch_sha'}:
        raise ValueError('Importacao real exige lote revisto')
    if not isinstance(grant['permission'],str) or not grant['permission'].strip() or len(grant['permission'])>500:
        raise ValueError('Permissao invalida')
    if not isinstance(grant['batch_sha'],str) or not re.fullmatch(r'[0-9a-f]{64}',grant['batch_sha']):
        raise ValueError('Hash de lote invalido')
    expires=day(grant['expires_on'])
    if expires is None or expires<today:raise ValueError('Permissao expirada')
    return dict(grant,expires_on=expires.isoformat())


def import_rows(path,mode,raw_rows,today,commit=False,grant=None):
    if mode=='real' and commit:grant=check_grant(grant,today)
    rows=[]; errors=[]; seen=set()
    for num,raw in enumerate(raw_rows,2):
        try:
            row=validate(raw,mode,today)
            if mode=='real' and commit and row['referencia_permissao']!=grant['permission']:raise ValueError('Permissao diferente do lote')
            key=(row['nipc'],row['ref_contrato'])
            if key in seen: raise ValueError('Duplicado no lote')
            seen.add(key);rows.append(row)
        except (ValueError,TypeError) as e: errors.append(f'Linha {num}: dados invalidos' if mode=='real' else f'Linha {num}: {e}')
    report={'modo':mode,'validos':len(rows),'erros':errors,'gravados':0,'ignorados':0,'dry_run':not commit}
    if errors: return report
    con=db_connect(path,mode)
    try:
        with con:
            if commit: con.execute('BEGIN IMMEDIATE')
            if commit and mode=='real' and con.execute('SELECT 1 FROM revoked WHERE permission=?',(grant['permission'],)).fetchone():
                raise ValueError('Permissao revogada')
            for row in rows:
                if commit and row['oposicao']=='sim':
                    con.execute('INSERT OR IGNORE INTO oposicoes VALUES (?,?,?)',(row['nipc'],row['referencia_fonte'],today.isoformat()))
                prev=con.execute('SELECT * FROM contratos WHERE nipc=? AND ref_contrato=?',(row['nipc'],row['ref_contrato'])).fetchone()
                if prev and prev['data_verificacao']>row['data_verificacao']:
                    report['ignorados']+=1; continue
                identical=prev and all(prev[k]==row[k] for k in FIELDS)
                if identical: report['ignorados']+=1
                elif commit:
                    con.execute(f'INSERT OR REPLACE INTO contratos ({",".join(FIELDS)}) VALUES ({",".join("?" for _ in FIELDS)})',[row[k] for k in FIELDS]);report['gravados']+=1
                if commit and mode=='real':
                    # A reviewed batch covers this exact current contract; old unreviewed rows stay blocked.
                    con.execute('INSERT OR REPLACE INTO grants VALUES (?,?,?,?,?)',(row['nipc'],row['ref_contrato'],grant['permission'],grant['expires_on'],grant['batch_sha']))
            if commit: audit(con,'import',report['gravados'],grant['batch_sha'] if mode=='real' else '')
    finally: con.close()
    return report


def register_opposition(path,mode,nipc,reference,today):
    if mode=='real' and not nipc_ok(nipc): raise ValueError('NIPC invalido')
    if mode=='demo' and not re.fullmatch(r'DEMO\d+',nipc): raise ValueError('Identificador demo invalido')
    if not reference.strip() or len(reference)>1000: raise ValueError('Referencia obrigatoria (maximo 1000 caracteres)')
    con=db_connect(path,mode)
    try:
        with con:
            con.execute('INSERT OR IGNORE INTO oposicoes VALUES (?,?,?)',(nipc,reference.strip(),today.isoformat()))
            audit(con,'opposition',1)
    finally: con.close()


def read_csv(path):
    if Path(path).stat().st_size>20*1024*1024: raise ValueError('CSV superior a 20 MiB')
    text=Path(path).read_text(encoding='utf-8-sig')
    if not text.strip(): raise ValueError('CSV vazio')
    try: dialect=csv.Sniffer().sniff(text[:4096],delimiters=',;\t')
    except csv.Error: dialect=csv.excel
    reader=csv.DictReader(io.StringIO(text),dialect=dialect)
    required=set(FIELDS)-set(['contacto_comercial','localidade','dimensao','operadora','servicos','mensalidade_eur','iva','inicio_fidelizacao','fim_fidelizacao','encargo_eur','data_encargo','qualidade_data','uso_comercial','referencia_permissao','oposicao'])
    if not required.issubset(reader.fieldnames or []): raise ValueError('Cabecalhos em falta: '+', '.join(sorted(required-set(reader.fieldnames or []))))
    if len(set(reader.fieldnames or []))!=len(reader.fieldnames or []): raise ValueError('Cabecalhos duplicados')
    rows=list(reader)
    if any(None in r for r in rows): raise ValueError('CSV com colunas a mais')
    return rows


def classify(row,today):
    end=day(row['fim_fidelizacao']); left=(end-today).days if end else None
    if row['uso_comercial']!='sim' or row['oposicao']!='nao': return 'bloqueado',left
    if (today-day(row['data_verificacao'])).days>MAX_AGE: return 'desatualizado',left
    if end is None: return 'sem_data',None
    if row['qualidade_data']!='confirmado': return 'por_confirmar',left
    if left<0:return 'passado',left
    if left<=30:return '0-30',left
    if left<=60:return '31-60',left
    if left<=90:return '61-90',left
    return '90+',left


def list_rows(path,mode,today,filters=None):
    filters=filters or {};con=db_connect(path,mode)
    try:
        con.execute('BEGIN')
        rows=[dict(x) for x in con.execute('SELECT * FROM contratos')]
        opposed={r[0] for r in con.execute('SELECT nipc FROM oposicoes')}
        granted={(x[0],x[1]):x[2] for x in con.execute('SELECT nipc,ref_contrato,permission FROM grants WHERE expires_on>=? AND permission NOT IN (SELECT permission FROM revoked)',(today.isoformat(),))} if mode=='real' else {}
    finally: con.close()
    opposed.update(r['nipc'] for r in rows if r['oposicao']=='sim')
    for r in rows:
        r['janela'],r['dias']=classify(r,today)
        if r['nipc'] in opposed or (mode=='real' and granted.get((r['nipc'],r['ref_contrato']))!=r['referencia_permissao']):r['janela']='bloqueado'
    # A missing contact is NOT invented. Only generic commercial contacts are intended.
    q=norm(filters.get('q',''))
    rows=[r for r in rows if (not q or q in norm(' '.join(r[k] for k in ('empresa','nipc','localidade','servicos','operadora')))) and all(not filters.get(k) or norm(r[k])==norm(filters[k]) for k in ('operadora','dimensao','janela'))]
    return sorted(rows,key=lambda r:(r['janela'] not in WINDOWS[:3],r['dias'] is None,r['dias'] if r['dias'] is not None else 0,r['empresa']))


def export(rows):
    out=io.StringIO(); w=csv.DictWriter(out,fieldnames=FIELDS+['janela','dias'],delimiter=';');w.writeheader()
    def safe(v):
        if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')): return "'"+v
        return v
    for r in rows:
        if r['janela']=='bloqueado': continue
        w.writerow({k:safe(v) for k,v in r.items()})
    return '\ufeff'+out.getvalue()


def demo_rows(today):
    out=[]; offsets=[0,7,30,31,45,60,61,75,90,91,150,-1,None,20,45,70,95,120,5,55]
    for i in range(100):
        op=('MEO','NOS','Vodafone','DIGI','NOWO')[i%5]
        sz='micro' if i<40 else 'pequena' if i<70 else 'media' if i<90 else 'grande'
        d=offsets[i%len(offsets)]
        end=today+dt.timedelta(days=d) if d is not None else None
        r=dict.fromkeys(FIELDS,'');r.update(empresa=f'Empresa ficticia {i+1:03d}',nipc=f'DEMO{i+1:03d}',localidade=('Faro','Lisboa','Porto','Setubal','Braga')[i%5],dimensao=sz,ref_contrato='demo-1',operadora=op,servicos='Fibra + voz movel',mensalidade_eur=str(35+i*4),iva='excluido',inicio_fidelizacao=(end-dt.timedelta(days=730)).isoformat() if end else '',fim_fidelizacao=end.isoformat() if end else '',encargo_eur='45.00' if end else '',data_encargo=today.isoformat() if end else '',qualidade_data='desconhecido' if end is None else 'estimado' if i%20==13 else 'confirmado',tipo_fonte='demo',referencia_fonte='Fixture sintetica, sem empresa real',data_verificacao=(today-dt.timedelta(days=100)).isoformat() if i%20==15 else today.isoformat(),uso_comercial='sim',referencia_permissao='SIMULACAO APENAS',oposicao='sim' if i%20==16 else 'nao')
        out.append(r)
    return out


def extract_draft(text):
    # Extract only explicit labelled values. No predictions or access to private systems.
    r=dict.fromkeys(FIELDS,''); evidence={}
    aliases={'empresa':r'empresa|denominacao social','nipc':r'nipc|nif da empresa','operadora':r'operadora|operador atual','servicos':r'servicos(?: contratados)?','mensalidade_eur':r'mensalidade(?: atual)?','inicio_fidelizacao':r'inicio (?:da )?fidelizacao','fim_fidelizacao':r'(?:fim|termo|termino) (?:da )?fidelizacao','encargo_eur':r'encargos?(?: de| por)? (?:cancelamento|cessacao antecipada)','data_encargo':r'data (?:do )?encargo'}
    for line in text.splitlines():
        if ':' not in line: continue
        label,value=line.split(':',1)
        for k,pattern in aliases.items():
            if re.fullmatch(pattern,norm(label)) and value.strip():
                value=value.strip()
                if k in ('inicio_fidelizacao','fim_fidelizacao','data_encargo'): value=iso(value)
                if k in ('mensalidade_eur','encargo_eur'): value=money(value)
                if k=='operadora':value=operator(value)
                if k in evidence and r[k]!=value: raise ValueError('Valores contraditorios no documento: '+k)
                r[k]=value;evidence[k]=line.strip()
    r['qualidade_data']='declarado' if r['fim_fidelizacao'] else 'desconhecido'
    r['uso_comercial']='nao';r['oposicao']='desconhecida'
    return {'rascunho':r,'evidencia':evidence,'aviso':'Extracao por regras, nao IA. Rever manualmente e preencher origem, permissao, data, IVA e referencia antes de importar.'}


def page(rows,mode,today,filters):
    e=lambda v:html.escape(str(v if v is not None else ''),quote=True)
    labels={'0-30':'0-30 dias','31-60':'31-60 dias','61-90':'61-90 dias','90+':'Mais de 90 dias','passado':'Prazo ultrapassado','sem_data':'Sem data','por_confirmar':'Por confirmar','desatualizado':'Desatualizado','bloqueado':'Uso bloqueado'}
    stats={k:sum(r['janela']==k for r in rows) for k in WINDOWS}
    cards=''.join(f'<div class="metric"><span>{e(labels[k])}</span><strong>{stats[k]}</strong></div>' for k in WINDOWS)
    def select(k,opts):return f'<select name="{k}"><option value="">Todos</option>'+''.join(f'<option value="{e(v)}" {"selected" if filters.get(k)==v else ""}>{e(labels.get(v,v))}</option>' for v in opts)+'</select>'
    columns=[('empresa','Empresa'),('nipc','NIPC'),('localidade','Localidade'),('dimensao','Dimensao'),('contacto_comercial','Contacto comercial'),('operadora','Operadora'),('servicos','Servicos'),('mensalidade_eur','EUR/mes'),('iva','IVA'),('inicio_fidelizacao','Inicio fidelizacao'),('fim_fidelizacao','Fim fidelizacao'),('encargo_eur','Encargo EUR'),('data_encargo','Data encargo'),('qualidade_data','Qualidade'),('dias','Dias'),('janela','Estado'),('data_verificacao','Verificado em'),('referencia_fonte','Fonte'),('referencia_permissao','Permissao'),('ref_contrato','Ref. contrato')]
    head=''.join(f'<th>{e(label)}</th>' for _,label in columns)
    data=''.join('<tr>'+''.join(f'<td>{e(labels.get(r[k],r[k]) if k=="janela" else r[k]) or "—"}</td>' for k,_ in columns)+'</tr>' for r in rows)
    banner='DEMONSTRACAO - 100 registos ficticios; nao utilizar comercialmente' if mode=='demo' else 'BASE REAL - so dados autorizados; confirmar prova de origem e permissao'
    params=urlencode({k:v for k,v in filters.items() if v})
    return f'''<!doctype html><html lang="pt"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Telecom Intelligence Portugal</title><style>
    *{{box-sizing:border-box}}body{{font:15px system-ui,sans-serif;background:#f4f6fa;color:#17233a;margin:0}}header{{background:#182d4e;color:white;padding:25px max(20px,4vw)}}h1{{font-size:25px;margin:0 0 8px}}main{{padding:22px max(20px,4vw)}}.banner{{padding:12px;background:#fff2cf;border:1px solid #e1cc91;border-radius:8px;margin-bottom:18px}}.metrics{{display:grid;grid-template-columns:repeat(auto-fit,minmax(125px,1fr));gap:10px}}.metric{{background:white;border:1px solid #dfe5ed;padding:14px;border-radius:9px}}.metric span{{color:#58677c;font-size:13px}}.metric strong{{display:block;font-size:27px;margin-top:8px}}form{{display:flex;gap:12px;flex-wrap:wrap;align-items:end;margin:22px 0}}label{{display:grid;gap:5px;font-size:12px}}input,select,button,.link{{padding:10px;border:1px solid #b9c5d6;border-radius:6px;background:white;color:#182d4e;font:inherit}}button,.link{{background:#234f91;color:white;text-decoration:none;cursor:pointer}}.table{{overflow:auto;background:white;border-radius:8px;border:1px solid #dfe5ed}}table{{border-collapse:collapse;min-width:1700px;width:100%;font-size:13px}}th,td{{padding:11px 12px;text-align:left;border-bottom:1px solid #e2e8ef;white-space:nowrap}}th{{background:#e8eef6;position:sticky;top:0}}small{{color:#526278}}footer{{margin-top:20px}}</style><header><h1>Telecom Intelligence Portugal</h1><div>Radar B2B | Empresas privadas | {today.isoformat()}</div></header><main><div class="banner">{banner}</div><div class="metrics">{cards}</div><form><label>Pesquisa<input name="q" value="{e(filters.get('q',''))}" placeholder="Empresa, NIPC, localidade"></label><label>Operadora{select('operadora',['MEO','NOS','Vodafone','DIGI','NOWO']+sorted(set(r['operadora'] for r in rows)-{'','MEO','NOS','Vodafone','DIGI','NOWO'}))}</label><label>Dimensao{select('dimensao',SIZES)}</label><label>Janela{select('janela',WINDOWS)}</label><button>Filtrar</button><a class="link" href="/export.csv?{e(params)}">Exportar CSV elegivel</a><a href="/">Limpar</a></form><h2>{len(rows)} registos</h2><p><small>O radar exige data confirmada, verificacao nos ultimos {MAX_AGE} dias, permissao declarada e ausencia de oposicao conhecida. Encargos referem-se a data indicada, nao a hoje. Os contadores refletem os filtros. A exportacao exclui registos com uso comercial bloqueado.</small></p><div class="table"><table><thead><tr>{head}</tr></thead><tbody>{data}</tbody></table></div><footer><small>Prototipo local de validacao. A origem e permissao declaradas precisam de verificacao humana. Nao envia mensagens nem acede a contas de operadores.</small></footer></main></html>'''


def read_auth_token(path):
    fd=os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0))
    with os.fdopen(fd,'rb') as f:
        info=os.fstat(f.fileno())
        if not stat.S_ISREG(info.st_mode) or (os.name=='posix' and (info.st_uid!=os.geteuid() or info.st_mode&0o077)):
            raise ValueError('Ficheiro de acesso deve ser privado (0600)')
        token=f.read(513).decode('ascii').strip()
    if not re.fullmatch(r'[A-Za-z0-9_-]{32,128}',token): raise ValueError('Token de acesso invalido')
    return token


def make_server(path,mode,port,today=None,auth_token=None):
    if mode=='real' and not auth_token: raise ValueError('Painel real exige autenticacao privada')
    if auth_token and not re.fullmatch(r'[A-Za-z0-9_-]{32,128}',auth_token): raise ValueError('Token de acesso invalido')
    expected=('Basic '+base64.b64encode(('telecom:'+auth_token).encode()).decode()).encode() if auth_token else None
    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            self.request.settimeout(8)
            super().setup()
        def do_GET(self):
            parsed=urlsplit(self.path)
            # Reject non-local Host headers to reduce DNS rebinding risk.
            if self.headers.get('Host','').split(':')[0] not in ('127.0.0.1','localhost'):
                self.send_error(403);return
            if expected is not None and not hmac.compare_digest(self.headers.get('Authorization','').encode('utf-8'),expected):
                self.send_response(401)
                self.send_header('WWW-Authenticate','Basic realm="Telecom private pilot"')
                self.send_header('Cache-Control','no-store')
                self.send_header('Content-Length','0')
                self.end_headers();return
            if len(self.path)>4096: self.send_error(414);return
            try: params=parse_qs(parsed.query,max_num_fields=12)
            except ValueError: self.send_error(400);return
            filters={k:v[0] for k,v in params.items() if k in ('q','operadora','dimensao','janela')}
            now=today or dt.date.today(); rows=list_rows(path,mode,now,filters)
            if mode=='real':
                rows=[r for r in rows if r['janela'] in WINDOWS[:3]]
            if parsed.path=='/': data=page(rows,mode,now,filters).encode();mime='text/html; charset=utf-8'
            elif parsed.path=='/api/contratos':data=json.dumps({'modo':mode,'data':now.isoformat(),'registos':rows},ensure_ascii=False).encode();mime='application/json; charset=utf-8'
            elif parsed.path=='/export.csv':data=export(rows).encode();mime='text/csv; charset=utf-8'
            else:self.send_error(404);return
            self.send_response(200);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            if parsed.path=='/export.csv': self.send_header('Content-Disposition',f'attachment; filename="contratos-{mode}.csv"')
            self.end_headers();self.wfile.write(data)
        def log_message(self,*args):pass
    return ThreadingHTTPServer(('127.0.0.1',port),Handler)


def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=('real','demo'),default='real');p.add_argument('--db');p.add_argument('--as-of',help='Data fixa de referencia para testes');sub=p.add_subparsers(dest='command',required=True)
    imp=sub.add_parser('import');imp.add_argument('csv');imp.add_argument('--commit',action='store_true');imp.add_argument('--manifest');sub.add_parser('demo'); sub.add_parser('report');opp=sub.add_parser('opposition');opp.add_argument('nipc');opp.add_argument('--reference',required=True);serve=sub.add_parser('serve');serve.add_argument('--port',type=int,default=8765);serve.add_argument('--auth-file');ext=sub.add_parser('extract');ext.add_argument('documento');ext.add_argument('--modelo-ia',help='Modelo Ollama local opcional');ext.add_argument('--csv-rascunho',help='Criar CSV para revisao humana; nao importa')
    a=p.parse_args();today=day(a.as_of) if a.as_of else dt.date.today();path=a.db or ROOT/f'contratos-{a.mode}.sqlite3'
    try:
        if a.mode=='real' and a.as_of and a.command not in ('report','extract'): raise ValueError('Data fixa apenas em ensaios demo')
        if a.command=='extract':
            from documents import extract
            if a.modelo_ia: raise ValueError('Ollama excluido deste projeto; use OCR e regras')
            result=extract(a.documento)
            if a.csv_rascunho:
                with open(a.csv_rascunho,'x',encoding='utf-8-sig',newline='') as f:
                    writer=csv.DictWriter(f,fieldnames=FIELDS,delimiter=';');writer.writeheader();writer.writerow({k:("'"+v if v.lstrip().startswith(('=','+','-','@')) else v) for k,v in result['rascunho'].items()})
            print(json.dumps(result,ensure_ascii=False,indent=2));return 0
        if a.command=='demo':
            if a.mode!='demo':raise ValueError('Use --mode demo')
            result=import_rows(path,a.mode,demo_rows(today),today,True)
        elif a.command=='import':
            if a.mode=='real':
                from intake import review_batch
                if not a.manifest: raise ValueError('Importacao real exige manifesto de origem e revisao')
                review,rows,grant=review_batch(a.csv,a.manifest,today,include_grant=True)
                if not review['ready_for_import']:
                    if a.commit: raise ValueError('Lote nao aprovado para importacao')
                    print(json.dumps(review,ensure_ascii=False,indent=2));return 1
            else: rows=read_csv(a.csv);grant=None
            result=import_rows(path,a.mode,rows,today,a.commit,grant)
        elif a.command=='opposition':
            register_opposition(path,a.mode,a.nipc,a.reference,today)
            result={'oposicao_registada':True,'modo':a.mode}
        elif a.command=='report':
            rows=list_rows(path,a.mode,today);result={'modo':a.mode,'data':today.isoformat(),'total':len(rows),'janelas':{k:sum(r['janela']==k for r in rows) for k in WINDOWS},'dimensoes':{s:sum(r['dimensao']==s for r in rows) for s in SIZES}}
        elif a.command=='serve':
            token=read_auth_token(a.auth_file) if a.auth_file else None
            if a.mode=='real' and not token: raise ValueError('Painel real exige --auth-file')
            c=db_connect(path,a.mode);c.close();srv=make_server(path,a.mode,a.port,today if a.as_of else None,token);print(f'Painel local: http://127.0.0.1:{a.port} ({a.mode})',flush=True)
            try:srv.serve_forever()
            except KeyboardInterrupt:pass
            finally:srv.server_close()
            return 0
        print(json.dumps(result,ensure_ascii=False,indent=2));return 1 if result.get('erros') else 0
    except (ValueError,OSError,sqlite3.Error,csv.Error,ImportError) as e: print(f'Erro: {e}',file=sys.stderr);return 1

if __name__=='__main__':sys.exit(main())
