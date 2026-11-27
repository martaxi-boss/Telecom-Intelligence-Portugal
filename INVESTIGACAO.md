# Registo da investigação — Portugal, telecomunicações empresariais privadas

Síntese das pesquisas efetuadas até 27/11/2026. Trata-se de pistas e documentação consultada na conversa, não de acordos assinados ou testes autenticados. Os resultados técnicos reproduzíveis estão nos ficheiros de testes do protótipo.

## Modelo internacional e exemplos portugueses

- [Smart Profile / Orange](https://smartprofile.io/success-story/success-story-orange/): caso de utilização comercial de informação sobre fornecedores e datas contratuais no Benelux. [Metodologia de campanhas](https://smartprofile.io/tele-campaigns/) e [integração de dados](https://smartprofile.io/market-activation-2/data-integration/). A cobertura portuguesa não está confirmada; a informação relevante obtida para mais de 46% dos alvos da Orange não equivale a datas confirmadas para 46%.
- [Trinity Leads](https://trinityleads.cloud/), [Lead Locators](https://leadlocators.co.uk/business-mobile-leads/), [Proper Leads](https://properleads.co.uk/business/), [Acceor](https://www.acceor.com/secteurs/prospection-b2b-telecoms/), [Utility Savings Guru](https://utilitysavingsguru.co.uk/services/contract-renewals): exemplos internacionais de qualificação comercial; cobertura em Portugal não confirmada.
- [Ontel](https://ontel.pt/empresas/), [DoLado](https://www.dolado.pt/), [PoupaX](https://poupax.com/telecomunicacoes), [Payper](https://www.payper.pt/): referências portuguesas de análise/recolha de dados apresentados pelo cliente. Não assumir autorização de cedência da carteira a terceiros.
- [Staples — processo de criação de leads](https://corporate.staples.pt/pt/pt/termos-e-condicoes-processo-criacao-de-leads-pacotes-tv-net-voz-movel): exemplo de recolha comercial de informação fornecida pelo interessado. Não demonstra uma base nacional privada acessível.

## Pistas para aquisição autorizada de dados

| Fonte | Interesse | Situação |
|---|---|---|
| [StreamRoad](https://streamroad.pt/servicos-comerciais/) | Infraestrutura tecnológica de 20 mil empresas e qualificação | Campos contratuais, microempresas, API e licença por confirmar |
| [DATA E](https://www.datae.pt/pt/barometro-telecomunicacoes-empresas) | Estudos de telecomunicações B2B | Informação individualizada por confirmar |
| [Benear](https://www.benear.com/) | Bases e enriquecimento comercial para telecomunicações | Amostra contratual não obtida |
| [LeadMarket](https://leadmarket.pt/servicos/base-de-dados-b2b/) | Qualificação personalizada B2B | Amostra contratual não obtida |
| [Between Percentages](https://www.betweenpercentages.pt/call-center.php) | Qualificação de PME | Cobertura e campos por confirmar |
| [Corpshore](https://corpshore.pt/en/bpo/vendas-e-geracao-de-leads/) | Recolha personalizada e CRM | Condições por confirmar |
| [Consulta Digital](https://consultadigital.pt/) / [Contrative](https://contrative.com/) | Canais profissionais multimarca | Acesso restrito à carteira/autorizações; campos de terceiros não comprovados |
| [eInforma](https://www.einforma.pt/faqs), [RevaliQ](https://www.revaliq.pt/), [Diretório FIZ](https://diretorio.fiz.co/) | Identificação empresarial inicial | Não demonstram datas de fidelização |
| [GlobalData](https://www.globaldata.com/marketplace/dataset/it-telecom-contracts/) / [HG Insights](https://rgi-fabric.hginsights.com/data/contracts) | Inteligência de contratos tecnológicos internacional | Cobertura portuguesa e dimensão das empresas não confirmadas |

Não houve pedido de amostras enviado, compra, entrega de credenciais ou confirmação de um fornecedor capaz de fornecer todos os campos pretendidos. Uma base empresarial simples não demonstra viabilidade comercial. O teste com referências públicas de 15 clientes privados (escolhidos a partir de casos de sucesso) identificou relações comerciais publicadas mas zero datas de fidelização; não é uma amostra representativa nem confirmação do fornecedor atual. Os ensaios de contratação pública ficam fora do objetivo.

## Operadoras e interoperabilidade

- A base de portabilidade tem finalidade regulada, não constitui uma base de prospeção comercial de fidelizações. Não foi comprovada uma base nacional de fidelizações privadas.
- Portais de cliente e APIs profissionais: acesso aos dados dentro da autorização da conta; documentação de APIs de rede não prova existência de API contratual de concorrentes.
- [CAMARA SubscriptionStatus](https://github.com/camaraproject/SubscriptionStatus): estado de subscrição móvel, não datas de fidelização nem mensalidade.
- [TMF651 Agreement Management](https://github.com/tmforum-apis/TMF651_AgreementManagement), [TMF637 Product Inventory](https://github.com/tmforum-apis/TMF637_ProductInventory), [TMF678 Customer Bill](https://github.com/tmforum-apis/TMF678_CustomerBill): especificações e modelos interoperáveis, não credenciais ou fontes de contratos portugueses.
- [Moloni Laravel](https://github.com/digitaldev-lx/laravel-moloni), [TOConline](https://github.com/vanillalternative/toc): integrações contabilísticas a avaliar apenas com empresa autorizada. Data de vencimento de fatura não é fim de fidelização.
- Documentação ANACOM sobre a faturação: [informação](https://anacom.pt/render.jsp?contentId=1459481). A fatura pode incluir data/encargos, quando as regras aplicáveis o exigem. Consultar documentação atual e condições específicas empresariais.

## Repositórios de referência, não integrados

- [Telecom Expenses](https://github.com/Enterprise-DNA-OS/telecom-expenses-for-claude-code), [EspoCRM](https://github.com/espocrm/espocrm), [Twenty CRM](https://github.com/twentyhq/twenty), [Contract Renewal Radar](https://github.com/devilmango/contract_renewal_radar), [B2B Contract Analytics](https://github.com/troymerales/b2b-contract-data-generator): modelos de gestão/renovação; este último usa dados simulados.
- [Invoice2data](https://github.com/invoice-x/invoice2data), [Docling](https://github.com/docling-project/docling), [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR), [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx): alternativas documentais.
- [OpnForm](https://github.com/OpnForm/OpnForm), [HeyForm](https://github.com/heyform/heyform), [Formbricks](https://github.com/formbricks/formbricks): recolha estruturada autorizada.

O protótipo é código original, não um fork. Não instalar estes componentes só por estarem listados. O acesso aos READMEs/esquemas de alguns projetos foi conseguido através do GitHub; os projetos externos não foram executados. Rever licenças e versões antes de reutilizar qualquer código.

## Bloqueios e critério de sucesso

As tentativas de acesso HTTP/Git direto no ambiente de execução falharam na resolução DNS, incluindo nova tentativa Git em 27/11/2026; o conector GitHub permitiu transferir o protótipo. Não é prova de bloqueio pelos fornecedores. Não existem chamadas autenticadas às APIs das operadoras executadas. O teste prioritário é uma amostra real autorizada de empresas privadas de todas as dimensões, com operador e data de fidelização comprovados, validação da atualidade, custo e direitos comerciais. Ver validacao_comercial.md para o protocolo. Não declarar os campos desconhecidos como confirmados.
