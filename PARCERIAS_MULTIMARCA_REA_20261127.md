# Plataformas de parceiros multimarca — investigação REA, 27/11/2026

## Evidência

Pedido telecom-rea-partner-export-20261127-r16; commit de transporte 48d8b2ffd167cf47a31872fa48a70305ddfced89. [Execução 46082575031](https://github.com/martaxi-boss/VPS/actions/runs/46082575031), artefacto 15236429576. ZIP exterior e interior inspecionados, CRC OK, report.json completed; logs END_TO_END=PASS. REA original privado 6.8.0, capture_process_scenario, evidência ev_6b9a30865051f24b14e7cda66e4438f707ed2a1b1e9a503f0c7cf8d89e7fd271, exit 0. Gate automático not_certified, assinatura técnica apenas. Saída efetiva do processo inspecionada. Não houve chamadas autenticadas, submissão de formulários, descoberta de endpoints não publicados ou descarregamento de registos contratuais.

## Resultados

| Página pública | HTTP | Termos esperados presentes |
|---|---:|---:|
| [Consulta Digital: parceiros](https://consultadigital.pt/index.php/parceiros/) | 200 | 4/4 |
| [Consulta Digital: demo CRM](https://consultadigital.pt/index.php/demo-crm/) | 200 | 1/4 |
| [Consulta Digital: proposta](https://consultadigital.pt/index.php/receber-proposta/) | 200 | 4/4 |
| [Consulta Digital: termos](https://consultadigital.pt/index.php/termos-e-condicoes/) | 200 | 4/4 |
| [Contrative: sobre](https://contrative.com/sobre) | 403 | Não avaliado |
| [Maintarget: parceria](https://www.maintarget.pt/2024/03/19/como-apoiamos-o-seu-investimento/) | 403 | Não avaliado |

O ensaio confirmou 13/16 expressões nas quatro páginas HTTP 200. Não encontrou referência explícita a fidelização, API, CSV, exportação ou renovação no texto examinado. A pesquisa web apresenta uma descrição comercial de criação automática de novas oportunidades ao longo do ciclo de serviços na demonstração CRM da Consulta Digital, mas essa descrição não foi reproduzida integralmente pelo REA. Não comprova campos de fidelização nem uma integração. Contrative e Maintarget foram analisados pela documentação pública indexada, não pela ligação direta VPS. Não contornar os HTTP 403.

## Adequação

- Consulta Digital: distribuição multimarca em Portugal, plataforma de gestão de carteira e oportunidades, proposta com carregamento voluntário de fatura, área reservada a revendedores mediante registo. O formulário declara finalidade de preparação de proposta; não atribui direitos de reutilização comercial por terceiros. Contacto institucional publicado na [página de parceiros](https://consultadigital.pt/index.php/ser-parceiro/): geral@consultadigital.pt. Candidato prioritário a pedido de parceria e exportação expressamente autorizada de carteira própria.
- Contrative: anuncia centralização de contratos e documentos de agentes autorizados em Portugal; acesso antecipado, não fornecedor de base nacional demonstrado. API e exportação não verificadas.
- Maintarget: rede de agentes/subagentes MEO, NOS e Vodafone, segmento empresarial disponível. Ferramentas de gestão e backoffice anunciados. Confirmar condições de parceria e escopo autorizado; acesso a carteira própria não implica acesso a toda a carteira das operadoras.

## Critérios de aceitação da fonte

Solicitar uma amostra anonimizada e esquema de exportação/API que incluam data de fim de fidelização verificável (distinta de vencimento de fatura e validade de promoção), identificador do serviço/contrato, operadora, mensalidade recorrente, data de verificação, origem e direitos de utilização. Confirmar cobertura exclusivamente empresarial privada em Portugal, possibilidade de receber dados de uma carteira de clientes legitimamente abrangida, preço e condições de oposição/revogação. Não presumir acesso nacional ou autorização de prospeção a partir da adesão como agente. Integração no software existente apenas após confirmação do formato e licença. Não criar conector sem fonte comprovada.

A última pesquisa Gmail aos quatro fornecedores anteriores não encontrou respostas; pedidos LeadMarket/BeNear continuam em rascunho. Não foram efetuados novos envios, candidaturas, compras ou alterações ao piloto instalado. Base de contratos reais continua sem fonte validada.
