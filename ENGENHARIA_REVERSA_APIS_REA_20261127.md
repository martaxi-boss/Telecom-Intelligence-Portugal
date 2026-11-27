# Engenharia reversa de especificações abertas — REA, 27/11/2026

## Evidência real
Pedido telecom-rea-open-schema-analysis-20261127-r13, commit de transporte f2cadb9700ddb01c034a4f58fd3548b16b554d35. [Execução 46080584514](https://github.com/martaxi-boss/VPS/actions/runs/46080584514), artefacto 15236837084. CRC dos dois ZIP OK, report.json completed, logs FERRARI_SKILL_JOB_STATUS=completed e FERRARI_SKILL_END_TO_END=PASS. REA original privado 6.8.0, capture_process_scenario, evidência ev_1c56ec8edc4277470f7bee9abbe5fdc680d42cefbaf0fdaf1f564116143c367a; exit 0. Gate automático not_certified, assinatura técnica apenas. Saída real inspecionada: 4/4 especificações verificadas pelo tamanho e hash de blob Git e analisadas estruturalmente. Nenhuma chamada a APIs operacionais de terceiros nem contrato real descarregado.

## Resultados

| Modelo público | Campos e interpretação | Decisão |
|---|---|---|
| TMF651 Agreement v4.0.0 | Agreement.agreementPeriod e AgreementTermOrCondition.validFor: validade geral do acordo/condição; não significam necessariamente fidelização | Candidato apenas mediante mapeamento e integração autorizada |
| TMF637 Product Inventory v4.0.0 | ProductTerm.duration/validFor, ProductPrice.recurringChargePeriod/price: condição de produto e preços recorrentes; Product.terminationDate significa cessação do produto | Candidato mediante confirmação semântica do fornecedor |
| TMF678 Customer Bill v4.0.0 | CustomerBill.paymentDueDate: vencimento da fatura; billingPeriod: ciclo de faturação | Complemento documental, não fonte de fidelização estruturada demonstrada |
| CAMARA SubscriptionStatus | voiceSmsIn, voiceSmsOut, dataService | Excluir para este objetivo: não fornece fidelização |

Nenhum campo com nome explicitamente identificador de fidelização/compromisso foi encontrado nos modelos selecionados das três especificações TMF; a análise não exclui extensões personalizadas. Não demonstrou que as operadoras portuguesas adotem estas interfaces, nem a respetiva disponibilidade comercial. Nenhum endpoint operacional consultado.

## Revisões verificadas

- [TMF651](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/008dae3a3f929c97a34f767d051981aadb285b6c/TMF651-Agreement-v4.0.0.swagger.json): SHA-256 b55f1514d566c7dee1b08b2a81a3b6e2292f9da079041bc3a3ca12eb2a0fb88a.
- [TMF637](https://github.com/tmforum-apis/TMF637_ProductInventory/blob/f598b4a02186071f2794b8f9b4f6904ef0a8aa52/TMF637-ProductInventory-v4.0.0.swagger.json): SHA-256 ab24403bf2b9fa6f122acad55042bb3cde0112ca2c84c614d74c6133708feded.
- [TMF678](https://github.com/tmforum-apis/TMF678_CustomerBill/blob/6d1628e7ac15f077083216f9bccd469e9f1af74f/TMF678-CustomerBill-v4.0.0.swagger.json): SHA-256 b51339eb36607466caca0e6e337cb1bbf76cf7525b736e4e594e4f3ec59b1a70.
- [CAMARA](https://github.com/camaraproject/SubscriptionStatus/blob/6e4f327ad30c152e298947158b428dd91c7374a7/code/API_definitions/subscription-status.yaml): SHA-256 c63aa9feb5a76f85b380c5be2e0070ac49f8ba583e96255db77b1d015a73362c.

## Via documental

[Lei 16/2022, artigo 122.º](https://diariodarepublica.pt/dr/detalhe/lei/16-2022-187481298): a faturação mensal dos serviços abrangidos deve indicar duração remanescente da fidelização e encargo de denúncia antecipada, com as exceções legais. Artigo 132.º prevê comunicação da data de fim antes de prorrogação automática, nos casos abrangidos. Não equivale a direito de acesso de terceiros às faturas. Não inferir uma data exata a partir de duração arredondada, vencimento, promoção ou prazo geral. Recolha com titular autorizado continua a via demonstrável; importação e uso comercial exigem verificação documental e direitos adequados.

## Estado

Nenhum conector adicional instalado; nenhum serviço ou base real alterados. Pesquisa Gmail sem respostas dos quatro fornecedores consultados. StreamRoad/DATA E anteriormente contactadas; LeadMarket/BeNear mantidas em rascunho. Antes de desenvolver adaptador TMF, obter especificação efetivamente fornecida por parceiro/operadora, campo comprovadamente relativo a fidelização, conta autorizada de teste e condições de utilização. A engenharia reversa de interfaces abertas resolve a compreensão técnica, não cria uma fonte de contratos privados nem autoriza acesso a sistemas reservados.
