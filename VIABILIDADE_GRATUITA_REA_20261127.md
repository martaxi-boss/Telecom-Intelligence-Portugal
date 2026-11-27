# Viabilidade de aquisição gratuita — 27/11/2026

Âmbito: contratos de telecomunicações de sociedades privadas portuguesas; sem contratos públicos, compra de dados, API paga, novas aplicações ou recolha não autorizada. A finalidade é comprovar a fonte antes de desenvolver mais o piloto v0.4.1.

## Evidências REA verificadas

- [Execução 46083503114](https://github.com/martaxi-boss/VPS/actions/runs/46083503114), pedido telecom-rea-free-open-data-20261127-r18, commit eca5db16d75ce35752ad83eb95284ca3df15ae00, artefacto 15238091778, evidência ev_2e0d7c6ea0686c831d0f282f7ec0ca2eb36a4ef0987be5efadea6d6443d4586e.
- [Execução 46083603675](https://github.com/martaxi-boss/VPS/actions/runs/46083603675), pedido telecom-rea-free-catalog-complete-20261127-r19, commit d22700a94a8e954328a5d4bb2a00e51840ecf2c1, artefacto 15238007125, evidência ev_d2e07c09b7e16c54eae9016b7756c7eead054a4bf2ee7c9c2aa392d1b477a810.

Nos dois ensaios, ZIP exterior/interior e CRC conferidos, report.status=completed, logs END_TO_END=PASS, processo exit 0. Gate automático not_certified; verificação técnica não certifica exatidão factual, licitude ou aquisição da fonte.

## APIs públicas e licenças

- [STAT.ANACOM, FAQ](https://stat.anacom.pt/pt-PT/FAQ/): informação agregada, não disponibiliza dados individuais/confidenciais, salvo quotas de mercado por operador. Área reservada mediante credenciais atribuídas pela ANACOM.
- [Dados.gov.pt](https://dados.gov.pt/pt/recursos/desenvolvimento/tutorial-api): pesquisa de metadados pelo endpoint público /api/1/datasets/. HTTP 200 para todas as quatro consultas iniciais: fidelizacao 0; contratos telecomunicacoes 0; telecomunicacoes 96 (20 títulos lidos na primeira consulta); ANACOM 4 (cobertura de redes fixas/móveis/satélite). Segundo ensaio: fidelização e contratos telecomunicações, 0; cada variante da pesquisa geral, 92 IDs distintos examinados em cinco páginas, total anunciado 96, 45 e 46 títulos distintos respetivamente. Quatro resultados por variante não reconciliados; paginação terminou, mas complete=false. Nenhum dos metadados examinados continha os sinais testados de fidelização, fim de contrato, renovação, empresas privadas ou contrato. Não foram lidos todos os conteúdos dos recursos; isto não constitui prova de ausência universal.
- [GLEIF](https://www.gleif.org/en/lei-data/gleif-api), [termos CC0](https://www.gleif.org/pt/meta/lei-data-terms-of-use/): consulta pública HTTP 200 com filtro de endereço legal PT e amostra de uma entidade; 19 011 registos LEI na resposta. Apenas esquema analisado, sem nomes ou identificadores de entidades registados. Inclui legalName, registeredAs, registeredAt, legalForm, status, endereço legal; sem campo telecom/contrato/fidelização. O total inclui entidades jurídicas diversas, não equivale a sociedades privadas ativas nem a oportunidades comerciais.
- [Publicações de registo comercial](https://registo.justica.gov.pt/Empresas/Publicacoes): consultas gratuitas de atos de registo, não de contratos telecom. [RNPC](https://irn.justica.gov.pt/Servicos/Empresas-e-outras-pessoas-coletivas/Registo-Nacional-de-Pessoas-Coletivas): cedência total/parcial do FCPC sujeita a protocolo e emolumentos. Não confundir consulta individual gratuita com exportação em massa livre.

## Repositórios

Cinco ficheiros de quatro repositórios públicos verificados por hash Git na VPS:
- [devPT public-data-portugal](https://github.com/devpt-org/public-data-portugal/tree/501fcb3d077ef9246e1790b17c65ebb172c258eb): índice de fontes públicas, não base de contratos privados.
- [invoice2data](https://github.com/invoice-x/invoice2data/tree/1b90f345c3ad06481f83103416113348ae081df6), MIT: modelos de fatura DIGI Espanha e Vodafone Países Baixos analisados; não incluem fidelização e não são modelos das operadoras portuguesas. A Vodafone inclui date_due, data de pagamento. É um leitor de documentos que o utilizador fornece.
- [Telecom Expenses](https://github.com/Enterprise-DNA-OS/telecom-expenses-for-claude-code/tree/e200e099672e40641c1e00549d1a4ebccc73a8cb), MIT: importação de ficheiros próprios e alertas de renovação; demonstração fictícia. Não fornece a fonte portuguesa.
- [Cusco](https://github.com/GustavoSena/cusco/tree/5e843edb6d82c9c9f20628e1cccd30b16f1fdc6d): consulta empresarial e contratação pública; não satisfaz o requisito de contratos privados.

Nenhum repositório foi instalado, nenhum contrato privado foi descarregado, nenhuma chamada autenticada ou alteração do piloto.

## Via sem aquisição paga de dados

O art. 122.º da [Lei 16/2022](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2022-187527517) determina que as faturas mensais dos serviços abrangidos incluam duração remanescente da fidelização e encargo de denúncia antecipada, e sejam enviadas gratuitamente ao utilizador final. A data exata deve ser confirmada no documento quando disponível; duração arredondada não autoriza inferir data exata. A titularidade e autorização continuam necessárias. Oferta semelhante de análise gratuita de documentos: [DoLado](https://www.dolado.pt/) (orientação consumidor), [CALLBACK](https://callback.pt/reduzir-custos-telecomunicacoes/) (empresarial), [Environe](https://environe.pt/telecomunicacoes) (recolha empresarial). Não significa que cedam os seus dados.

Proposta: validar o modelo de recolha voluntária com empresas participantes, usando os seus próprios documentos e o piloto existente, oferecendo análise de custos e aviso de renovação. Permissão para análise, conservação e marketing devem ser tratadas separadamente conforme aplicável; não exigir cedência para finalidades não necessárias. Primeiro pequeno lote real de 10 a 20 sociedades voluntárias, tentar representar cinco operadores; documentos minimizados/ocultação de informação desnecessária, transporte privado (nunca no GitHub público), revisão por titular e confronto com datas expressas. Sem aprovação da fonte e das permissões, não inserir no radar comercial. O custo de aquisição de documento pode ser zero; angariação, revisão, tempo e infraestrutura podem ter custos. Não se demonstrou cobertura nacional nem capacidade de angariar empresas gratuitamente em escala.

Não há fonte aberta comprovada que entregue gratuitamente datas reais de fidelização, operadora e mensalidade de todas as empresas privadas. A via gratuita proposta é uma recolha de primeira parte gradual, não uma base nacional já existente. Continuam pendentes as respostas dos fornecedores; pesquisa Gmail nesta etapa sem respostas dos cinco consultados. Não criar conector, website, instalação ou outro projeto até comprovar disponibilidade de dados reais e viabilidade económica.
