"""Review a supplier batch without disclosing individual records. Manifest is human attestation."""
import argparse,csv,datetime as dt,hashlib,io,json
from pathlib import Path
import app

FIELDS={'csv_sha256','source','permission_reference','purpose','reviewed_by','review_date','expires_on','approved'}
PURPOSE='prospecao_b2b_telecom_pt'

def review_batch(csv_path,manifest_path,today,include_grant=False):
    mp=Path(manifest_path)
    if mp.stat().st_size>32768: raise ValueError('Manifesto demasiado grande')
    m=json.loads(mp.read_text(encoding='utf-8'))
    if not isinstance(m,dict) or set(m)!=FIELDS: raise ValueError('Esquema de manifesto invalido')
    if any(not isinstance(m[k],str) or not m[k].strip() or len(m[k])>500 for k in FIELDS-{'approved'}):
        raise ValueError('Campos de revisao obrigatorios')
    if type(m['approved']) is not bool or m['purpose']!=PURPOSE: raise ValueError('Aprovacao ou finalidade invalida')
    p=Path(csv_path)
    with p.open('rb') as f: raw=f.read(20*1024*1024+1)
    if len(raw)>20*1024*1024 or hashlib.sha256(raw).hexdigest()!=m['csv_sha256']: raise ValueError('CSV demasiado grande ou hash diferente')
    reviewed=app.day(m['review_date']);expires=app.day(m['expires_on'])
    if not reviewed or not expires or reviewed>today or expires<today or expires<reviewed: raise ValueError('Revisao ou permissao fora da validade')
    text=raw.decode('utf-8-sig')
    if not text.strip(): raise ValueError('CSV vazio')
    try: dialect=csv.Sniffer().sniff(text[:4096],delimiters=',;\t')
    except csv.Error: dialect=csv.excel
    reader=csv.DictReader(io.StringIO(text),dialect=dialect)
    headers=reader.fieldnames or []
    if len(set(headers))!=len(headers) or not {'empresa','nipc','ref_contrato','tipo_fonte','referencia_fonte','data_verificacao'}.issubset(headers):
        raise ValueError('Cabecalhos invalidos')
    rows=list(reader)
    counts={s:0 for s in app.SIZES}; seen=set();companies={};errors=0;confirmed=0;eligible=0
    for raw_row in rows:
        try:
            if None in raw_row:raise ValueError('Colunas a mais')
            row=app.validate(raw_row,'real',today)
            k=(row['nipc'],row['ref_contrato'])
            if k in seen: raise ValueError('Contrato duplicado')
            seen.add(k)
            if row['referencia_permissao']!=m['permission_reference'] or row['tipo_fonte'] not in ('fornecedor_licenciado','titular_autorizado','parceiro_autorizado'):
                raise ValueError('Origem ou permissao nao corresponde ao manifesto')
            if row['nipc'] in companies and companies[row['nipc']]!=row['dimensao']: raise ValueError('Dimensoes contraditorias')
            companies[row['nipc']]=row['dimensao']
            confirmed+=row['qualidade_data']=='confirmado'
            eligible+=app.classify(row,today)[0] in app.WINDOWS[:3]
        except (ValueError,TypeError): errors+=1
    for s in companies.values():counts[s]+=1
    report={'registos':len(rows),'empresas_unicas':len(companies),'dimensoes':counts,'datas_confirmadas_declaradas':confirmed,'elegiveis_antes_de_oposicoes_historicas':eligible,'linhas_invalidas':errors,'ready_for_import':bool(m['approved'] and rows and not errors),'nota':'Revisao humana registada; origem, direitos e exatidao nao verificados independentemente.'}
    grant={'permission':m['permission_reference'],'expires_on':expires.isoformat(),'batch_sha':m['csv_sha256']}
    return (report,rows,grant) if include_grant else (report,rows)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('csv');p.add_argument('manifest');a=p.parse_args()
    try:
        report,_=review_batch(a.csv,a.manifest,dt.date.today());print(json.dumps(report,ensure_ascii=False,indent=2));return 0 if report['ready_for_import'] else 1
    except (ValueError,OSError) as exc:print(json.dumps({'erro':str(exc)},ensure_ascii=False));return 1
if __name__=='__main__':raise SystemExit(main())
