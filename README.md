# Telecom Intelligence Portugal — piloto v0.4.1

71/71 testes selecionados aprovados na VPS. O leitor acrescenta candidatos de fidelização por serviço, sempre sujeitos a revisão humana. A atualização do software instalado é registada separadamente no Bootstrap. Sem dados reais obtidos ou autorização contratual de operadoras.

---

# Telecom Intelligence Portugal — piloto privado v0.4

**59/59 testes relevantes aprovados na VPS, sem Ollama.** Código testado: 2265a73f121b12d291a506457befc47dcef9f64c. Operação de licenças com expiração/revogação e backups autenticados AES-256-GCM em [OPERACAO_PRIVADA.md](OPERACAO_PRIVADA.md). Ler [BOOTSTRAP.md](BOOTSTRAP.md), [PILOTO_PRIVADO.md](PILOTO_PRIVADO.md) e [VALIDACAO_20261127.md](VALIDACAO_20261127.md). Os comandos de importação e autenticação v0.3 continuam válidos; as novas licenças são obrigatórias e persistentes. Piloto instalado e verificado na VPS (pasta exclusiva, 63,1 MiB de ficheiros, sem serviço persistente). Ainda não há contratos privados reais, autorização contratual de operadoras, nem certificação independente de produção. Não expor à Internet.

---

# Telecom Intelligence Portugal — piloto privado v0.3

**Versão testada na VPS: 50/50 testes relevantes, sem Ollama.** Código de referência d6a4173cb6aa3d1ce35c6b55fcc58a281743c58b. A aplicação continua um piloto local: não há amostra de contratos privados reais, conector autenticado de operador nem deployment de produção. Não expor a API/painel à Internet.

Ler primeiro [BOOTSTRAP.md](BOOTSTRAP.md), [PILOTO_PRIVADO.md](PILOTO_PRIVADO.md) e [VALIDACAO_20261127.md](VALIDACAO_20261127.md). As instruções abaixo são a documentação histórica da v0.2; para importação real e acesso ao painel prevalecem as instruções v0.3 em PILOTO_PRIVADO.md. A opção Ollama foi excluída e é rejeitada pela CLI. SHA256SUMS refere-se ao arquivo histórico no commit 6f3fbbc87097c67bdfd42f2a72900cdc102f2f02.

---

# Telecom Intelligence Portugal - prototipo 0.2

Radar local de renovacoes de telecomunicacoes para empresas privadas portuguesas. Inclui importacao CSV, SQLite, painel web local, filtros, exportacao, API local de leitura, extracao de campos explicitamente etiquetados em texto e testes automaticos. O radar base requer Python 3.10+ sem dependencias. A leitura documental necessita das dependencias opcionais indicadas abaixo.

**Estado:** prototipo tecnico executado e testado em 27/11/2026. A base real esta vazia: nao foi adquirida, recebida ou consultada nenhuma amostra autorizada de contratos privados portugueses. Os 100 registos de demonstracao sao completamente ficticios. Nao existem conectores autenticados a operadoras. A v0.2 integra leitura PDF e OCR neuronal local; o conector semantico Ollama foi testado com respostas simuladas, sem modelo real instalado. Nao e um sistema comercial de producao pronto a expor na Internet.

## Arranque imediato (Ubuntu / Windows)

Descompactar o ZIP e abrir um terminal na pasta `telecom_intelligence_pt`.
Em Windows, usar `py -3` em vez de `python3`, se necessario.

```sh
python3 -m unittest -v test_app
python3 app.py --mode demo --as-of 2026-11-27 demo
python3 app.py --mode demo --as-of 2026-11-27 report
python3 app.py --mode demo --as-of 2026-11-27 serve
```

Abrir http://127.0.0.1:8765/ no navegador da mesma maquina. O modo demo tem data de referencia fixa para reproduzir o ensaio. Ctrl+C termina o servidor. Para uma demonstracao relativa ao dia de hoje, usar uma base demo nova e omitir `--as-of`.

Para ensaiar o CSV em vez de gerar a demonstracao:

```sh
python3 app.py --mode demo --db ensaio.sqlite3 --as-of 2026-11-27 import amostra_100_ficticios.csv
python3 app.py --mode demo --db ensaio.sqlite3 --as-of 2026-11-27 import amostra_100_ficticios.csv --commit
```

## Entrada real (apenas quando houver dados legitimamente disponibilizados)

O ficheiro `modelo_importacao.csv` contem os cabecalhos de entrada. Preencher/mapping de uma exportacao autorizada do fornecedor, ou dados disponibilizados pelos titulares dos contratos. CSV UTF-8, separador ponto e virgula, virgula ou tabulacao. Campos de data AAAA-MM-DD ou DD/MM/AAAA. Valores decimais em euros, sem somar IVA automaticamente.

```sh
python3 app.py --mode real import contratos_autorizados.csv
python3 app.py --mode real import contratos_autorizados.csv --commit
python3 app.py --mode real report
python3 app.py --mode real serve
```

A primeira importacao e apenas validacao (pode criar o esquema vazio); `--commit` grava o lote. Um erro de validacao impede a gravacao de todo o lote. A chave NIPC + referencia local de contrato permite varios contratos da mesma empresa. Um registo mais antigo nao substitui um mais recente; reimportacoes identicas sao ignoradas. O numero NIPC e validado sintaticamente e por digito de controlo, nao consultado no registo comercial. Nao ha verificacao automatica da existencia da empresa ou dos direitos alegados no CSV.

### Dicionario de campos

| Campo | Descricao |
|---|---|
| empresa, nipc | Denominacao e identificador fiscal da pessoa coletiva. Obrigatorios. |
| contacto_comercial, localidade | Contacto geral da empresa, preferencialmente funcional, nao contacto privado de um individuo. Podem ficar vazios. |
| dimensao | micro / pequena / media / grande / desconhecida; preencher com informacao fundamentada. |
| ref_contrato | Identificador local estavel e nao secreto do contrato. Obrigatorio. |
| operadora | MEO, NOS, Vodafone, DIGI, NOWO ou outra. ZON e normalizada para NOS. Pode ficar vazia. |
| servicos | Descricao dos servicos identificados. |
| mensalidade_eur, iva | Montante recorrente, nao total ocasional da fatura; IVA incluido / excluido / desconhecido. |
| inicio_fidelizacao, fim_fidelizacao | Datas reais da fidelizacao, nao datas de pagamento. Vazio se desconhecido. |
| encargo_eur, data_encargo | Encargo de cessacao na data de referencia, nao estimado automaticamente. Se existir montante, a data e obrigatoria. |
| qualidade_data | confirmado (revisado contra evidencia), declarado (informacao do titular nao comprovada), estimado, desconhecido. So confirmado pode entrar no radar. |
| tipo_fonte | fornecedor_licenciado / titular_autorizado / parceiro_autorizado / publicacao_empresarial. `demo` apenas para simulacoes. |
| referencia_fonte, data_verificacao | Referencia auditavel da fonte e data da ultima verificacao; obrigatorias. Nao inserir credenciais. |
| uso_comercial | sim / nao (por defeito nao). Marcar sim apenas se existir fundamento e direitos de utilizacao adequados. |
| referencia_permissao | Referencia do acordo, licenca ou avaliacao documentada da permissao. Obrigatoria se uso comercial=sim. |
| oposicao | sim / nao / desconhecida. `nao` apenas apos verificacao adequada; desconhecida bloqueia o radar. |

As referencias e o estado de verificacao sao declaracoes do importador, nao um certificado legal nem confirmacao independente. Uma oposicao conhecida num contrato bloqueia os demais do mesmo NIPC no painel. Registar oposicoes numa lista central persistente e definir politicas de revogacao antes do uso em producao. Confirmar os requisitos legais aplicaveis a cada canal de contacto, incluindo a Lei 41/2004 e RGPD quando aplicavel, antes de qualquer campanha. O programa nao envia comunicacoes.

### Radar

Regras selecionadas para este prototipo: 0-30, 31-60 e 61-90 dias inclusivos; mais de 90 dias; prazo ultrapassado; data desconhecida; por confirmar; desatualizado (ultima verificacao ha mais de 90 dias); bloqueado (sem permissao comercial ou oposicao desconhecida/conhecida). O fim da fidelizacao nao prova que o servico termina ou que existe interesse em mudar. Nao se extrapola uma data a partir de uma mensalidade, prefixo telefonico, data de vencimento da fatura ou inicio de atividade.

### API local

- `GET /api/contratos?operadora=NOS&janela=31-60`
- `GET /export.csv?dimensao=micro` (exclui registos bloqueados)
- `GET /?q=empresa`

A API e o painel so escutam em 127.0.0.1. Nao tem autenticacao multiutilizador. Nunca publicar esta porta diretamente na Internet. Para um ensaio numa VPS, manter loopback e utilizar um tunel SSH autorizado, por exemplo `ssh -L 8765:127.0.0.1:8765 utilizador@servidor`. Antes de producao: autenticacao, controlo de acessos, cifragem, auditoria, backups, retencao e eliminacao de dados, gestao persistente de oposicoes e validacao de escalabilidade. Nao foram testadas cargas de producao.

## Extracao documental v0.2

O leitor local suporta TXT, PDF com texto, PDF digitalizado, PNG e JPEG. Usa pypdf para texto, PDFium para rasterizar paginas sem texto suficiente e Tesseract 5 com o modelo neuronal LSTM em portugues para OCR. O extrator de campos aplica regras conservadoras; nao confunde vencimento da fatura com fidelizacao nem total a pagar com mensalidade. Um SHA-256 identifica a origem e cada campo inclui pagina/linha de evidencia. Nao ha gravacao automatica na base.

### Instalar dependencias opcionais (Ubuntu)

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-documents.txt
sudo apt install tesseract-ocr tesseract-ocr-por
```

Em Windows, criar ambiente virtual com `py -3 -m venv .venv`, ativar `.venv\Scripts\activate` e instalar as dependencias Python e Tesseract 5 com idioma `por`, adicionando o executavel ao PATH. Windows nao foi testado nesta versao. O OCR e aplicado apenas quando necessario. Limites: 20 MiB, 30 paginas, 20 megapixeis por imagem, 100 mil caracteres. PDFs protegidos nao sao desbloqueados. Documentos com layouts complexos, baixa resolucao, tabelas ou rotulos nao reconhecidos podem exigir leitura manual. Nao se deve usar ficheiros nao confiaveis em producao sem isolamento adicional.

```sh
python3 app.py extract fatura_exemplo_ficticia.pdf --csv-rascunho rascunho.csv
```

A saida JSON inclui os valores, as evidencias, avisos e origem. O CSV e um rascunho, sem autorizacao comercial e sem verificacao confirmada. Nao substitui um ficheiro existente. Se abrir o CSV numa folha de calculo, valores iniciados por caracteres de formula sao prefixados por apostrofo para reduzir o risco de execucao de formulas. Rever os valores originais nas evidencias antes de importar. Completar e verificar referencia de contrato, tipo de fonte, data de verificacao, direitos de utilizacao, oposicao e qualidade da data. Depois usar o fluxo normal de importacao com validacao sem `--commit` primeiro. Documentos ficticios devem permanecer no modo demo.

### IA semantica opcional

O conector Ollama utiliza o endpoint local `127.0.0.1:11434`, sem chamadas diretas para servicos externos. Configurar o Ollama com a cloud desativada (`OLLAMA_NO_CLOUD=1`) e usar exclusivamente um modelo local previamente instalado. O conector devolve sugestoes de campos e linhas de evidencia, sem alterar o rascunho nem importar dados. Rejeita sugestoes sem correspondencia literal na linha indicada, mas isso nao prova que a classificacao semantica esteja correta. A revisao humana e obrigatoria. O modelo nao recebe ferramentas nem acesso a sistemas privados.

```sh
python3 app.py extract fatura_exemplo_ficticia.pdf --modelo-ia qwen2.5:3b
```

O nome acima e apenas um exemplo de modelo local, nao um modelo instalado ou testado neste ambiente. Se o Ollama nao estiver disponivel, o leitor conserva o resultado das regras e emite um aviso. O teste simulado verifica a validacao de evidencias, nao a exatidao de um modelo real. A integracao semantica real continua por validar. A leitura documental foi testada com documentos sinteticos, nao com faturas reais de cada operadora. Nao obtem contratos privados nem resolve a origem comercial dos dados.

### Reproduzir os 39 testes

```sh
pip install -r requirements-tests.txt
python3 -m unittest -v
```

Os testes de imagem precisam de Tesseract com idioma por e da fonte DejaVu Sans instalada no sistema (Ubuntu: `fonts-dejavu-core`). Incluem 22 testes do radar e 17 testes documentais; a parte semantica usa respostas simuladas. Registo em `testes_v02.txt`.

## Ficheiros

- `app.py`: motor, CLI, servidor local.
- `documents.py`: extrator documental e conector semantico opcional.
- `test_documents.py`, `testes_v02.txt`: novos testes e registo completo.
- `requirements-documents.txt`, `requirements-tests.txt`: dependencias opcionais.
- `fatura_exemplo_ficticia.pdf`, `extracao_pdf_exemplo.json`: exemplo sintetico e resultado de leitura.
- `test_app.py` / `testes.txt`: 22 testes automaticos executados e respetivo registo.
- `modelo_importacao.csv`: esquema vazio para dados autorizados.
- `amostra_100_ficticios.csv`: 100 empresas ficticias (40 micro, 30 pequenas, 20 medias e 10 grandes).
- `resultado_demo.json` / `resultado_real.json`: resultados em 27/11/2026; base real vazia.
- `fatura_exemplo_ficticia.txt` / `extracao_exemplo.json`: exemplo documental sintetico e resultado.
- `validacao_comercial.md`: fontes verificadas, condicoes para amostra real e criterios propostos para decidir o investimento.

## Licenca e privacidade

Codigo original do prototipo disponibilizado para utilizacao e adaptacao. Nao contem codigo copiado dos projetos externos citados. Nao contem dados de clientes reais, chaves API, credenciais ou ligacoes a bases privadas. A aplicacao nao foi instalada na VPS nem foi feita qualquer compra de dados.
