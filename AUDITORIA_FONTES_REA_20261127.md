# Auditoria de fontes contratuais — REA, 27/11/2026

Pedido telecom-rea-supplier-schema-20261127-r11, commit de transporte a3b4a7d66f34333383db2485865fbe327ed6c050. [Execução 46079960605](https://github.com/martaxi-boss/VPS/actions/runs/46079960605), artefacto 15236706584. ZIP exterior/interior CRC sem erros; report.json completed; logs END_TO_END=PASS; REA 6.8.0 capture_process_scenario, evidência ev_c987f0f533d6cdd2620cb3f5f3efc87e45aa0ef6f7e3e51d6010c29a71b990f4, exit 0. Gate automático not_certified, assinatura técnica apenas. Saída efetiva do processo inspecionada.

## Verificação HTTPS das páginas públicas

| Fonte | Resultado | Termos previstos encontrados |
|---|---|---:|
| HG Insights esquema | 200 | 6/6 |
| HG Insights metodologia | 200 | 5/5 |
| GlobalData | 200 | 5/5 |
| Smart Profile / Orange | 200 | 3/3 |
| LeadMarket | 403 | Não avaliado pelo REA |
| BeNear | URLError | Não avaliado pelo REA |
| DATA E | 200 | 3/3 |
| Staples | 200 | 4/4 |
| Trinity | 200 | 4/4 |
| Proper Leads | 200 | 4/4 |

O teste limita-se ao conteúdo público: 8/10 HTTP 200, 34/34 termos nas oito páginas acessíveis. Nenhum acesso autenticado, nenhum registo contratual descarregado ou importado. Erros 403 e URLError não foram contornados. Não equivale a uma verificação de dados ou licença.

## Adequação à finalidade do projeto

- [HG Insights company-contracts](https://phoenix.hginsights.com/docs/mcp-tools/company-contracts): esquema com start_date, end_date, customer_name, signing_country, contract_term_months, deal_value. [Metodologia](https://rgi-fabric.hginsights.com/data/contracts): contratos de outsourcing ICT/BPO, sobretudo serviços de integradores, obtidos de fontes públicas (inclui contratação pública). [Limites MCP](https://phoenix.hginsights.com/docs/mcp-tools/overview): não inclui renovações de produto e licença MCP não permite alimentar um sistema de registo; para isso usar API/SaaS licenciada. [API documentada](https://data-docs.hginsights.com/v2/guides/understanding-hg-data): /contracts/search, dependente de subscrição. Não integrar: cobertura de fidelizações reais MEO/NOS/Vodafone/DIGI/NOWO em Portugal não confirmada.
- [GlobalData](https://www.globaldata.com/marketplace/dataset/it-telecom-contracts/): 3 068 registos globais, 1 938 empresas públicas/privadas, API/FTP. Sem confirmação de fidelizações portuguesas ou de cobertura de microempresas; não adquirir sem amostra.
- [Smart Profile / Orange Bélgica](https://smartprofile.io/success-story/success-story-orange/): evidência comercial do uso de datas de fim de contratos telecom. [MarketBase](https://smartprofile.io/market-insights/) centrada no Benelux; [campanhas](https://smartprofile.io/tele-campaigns/) recolhem intenção de mudança e expiração por contacto direto. Referência metodológica, não fonte portuguesa comprovada.
- [LeadMarket](https://leadmarket.pt/servicos/base-de-dados-b2b/): qualificação B2B e segmentação por setor, dimensão, faturação e região; [contacto institucional](https://leadmarket.pt/termos-e-condicoes/) geral@leadmarket.pt. Conteúdo consultado por pesquisa web, não pelo REA (403). Datas e direitos de fornecimento por confirmar.
- [BeNear](https://www.benear.com/): listbroking e enriquecimento comercial, incluindo setor telecom; contacto institucional geral@benear.pt. Conteúdo consultado por pesquisa web, não pelo REA (URLError). Não confundir referências comerciais com prova atual de conformidade ou licença.
- [DATA E](https://www.datae.pt/en/business-telecommunications-barometer): barómetro empresarial desde 2000, sociedades e empresários individuais; plataforma autenticada de estudos e cruzamentos estatísticos. [Estudos ad hoc](https://www.datae.pt/pt/estudos-ad-hoc) podem ser relevantes, mas não confirmam disponibilização de registos individualizados.
- [Staples](https://corporate.staples.pt/pt/pt/termos-e-condicoes-processo-criacao-de-leads-pacotes-tv-net-voz-movel): termos do processo de leads incluem operador atual, data de fim de contrato, valor mensal, NIF. Prova que existe um mecanismo português de recolha declarada desses campos, não prova de venda de dados nem de cobertura empresarial.
- [Trinity](https://trinityleads.cloud/) e [Proper Leads](https://properleads.co.uk/business/): qualificação de contratos e renovação no Reino Unido; não assumida cobertura portuguesa.

## Encaminhamento

As duas vias prioritárias continuam a ser amostra licenciada com datas comprovadas ou recolha autorizada junto de titulares. Pedidos a StreamRoad/DATA E já enviados em intervenção anterior; pesquisa Gmail nesta etapa sem respostas encontradas. Criados dois rascunhos novos para LeadMarket e BeNear, não enviados, sem compra ou compromisso. Solicitam amostra inicial anonimizada e eventual lote autorizado de 100 empresas por dimensão, custo, direitos, evidência, CSV/API; se inexistente, proposta de recolha direta. Repositório público: não guardar conteúdo privado de emails, amostras ou credenciais.

Não houve instalação ou alteração à VPS nem ao código comercial. Não há fonte real autorizada validada, nem amostra de contratos. A prioridade é confirmar a fonte em vez de acrescentar software. 
