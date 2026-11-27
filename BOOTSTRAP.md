# Telecom Intelligence Portugal — bootstrap e decisões vigentes

Atualizado em 27/11/2026. Repositório oficial: martaxi-boss/Telecom-Intelligence-Portugal; branch main. Projeto autónomo, não confundir com os restantes projetos do proprietário.

## Objetivo fixado pelo proprietário

Plataforma independente de inteligência comercial B2B para empresas privadas portuguesas de todos os calibres: micro, pequenas, médias e grandes. Identificar operador atual (MEO, NOS/ZON, Vodafone, DIGI, NOWO e outros), NIPC, serviços, mensalidade recorrente, fim de fidelização comprovado, encargos datados, contactos comerciais gerais disponíveis e oportunidades de renovação a 30/60/90 dias. Contratação pública excluída do objetivo principal. Não apresentar estimativas como datas reais.

## Decisões vigentes

- Não instalar Ollama, modelos de IA locais, Open WebUI ou dependências de IA adicionais na VPS. Não são necessários para o objetivo inicial. A opção semântica presente no código e README originais v0.2 é histórica, facultativa e deve permanecer desativada. Não usar a opção --modelo-ia. Preservamos a versão original integral para reprodutibilidade; não se trata de uma decisão para instalar ou ativar o conector.
- Reutilizar o motor local de PDF/TXT/imagem e OCR em português (Tesseract), com revisão humana antes de importar. Não iniciar serviços novos sem necessidade comprovada.
- Gestão técnica pelo mecanismo existente GitHub Actions → SSH/VPS (Ferrari/REA, quando disponível), com pasta isolada por projeto. Não instalar globalmente, alterar outros projetos, expor a porta 8765, nem iniciar deployment sem validação e autorização apropriadas.
- Não comprar dados nem contratar serviços antes de demonstrar a origem, cobertura, custo e direitos da amostra. Não aceder a contratos privados de terceiros sem autorização. Respeitar licenças, oposição, finalidade e minimização.
- O repositório é público na data do registo. Nunca inserir credenciais, documentos de clientes, dados contratuais reais, bases SQLite de produção, tokens ou detalhes sensíveis de infraestrutura no Git. Utilizar armazenamento privado e controlos de acesso para dados reais.

## Estado real

A versão 0.2 contém 18 ficheiros originais, recuperados do ZIP entregue ao proprietário, com hashes Git coincidentes. O ZIP original tinha SHA-256 7e9760008f76f61e9ef72c0b33cbf361b76a8426c323d510cca80ed1b3485be1. Os testes originais passaram 39/39; foram repetidos no conteúdo extraído do ZIP em 27/11/2026 e passaram novamente 39/39 (4,082 s). Os três testes semânticos usam mocks; nenhum LLM real foi executado. Os testes e dados são sintéticos; não certificam uso comercial real ou produção. A demonstração contém 100 empresas fictícias (40 micro, 30 pequenas, 20 médias, 10 grandes), 60 elegíveis dentro da janela de 90 dias; a base real tem zero contratos. Não foi feita instalação na VPS.

| Componente | Estado |
|---|---|
| Radar, CSV, SQLite, painel/API local, validação de dados | 22 testes aprovados na VPS |
| PDF/OCR | 14 testes documentais aprovados na VPS com OCR português, sem Ollama; faturas reais por validar |
| Ollama | Excluído da implementação |
| APIs contratuais autorizadas de operadoras | Não validadas |
| Dados contratuais reais de empresas privadas portuguesas | Não obtidos |
| Deployment e segurança de produção | Pendentes |

## Próximas etapas, pela ordem

1. Confirmar uma fonte autorizada de contratos privados portugueses (StreamRoad, DATA E, Benear, LeadMarket e restantes fornecedores documentados). Pedir uma amostra de 100 empresas privadas segmentada por dimensão, não apenas uma base de contactos. Validar operador, fim de fidelização, origem e direitos; consultar os critérios propostos em validacao_comercial.md. O limiar de 80% é proposta de teste, não uma cobertura demonstrada.
2. Verificar os canais profissionais e APIs contratuais de MEO, NOS, Vodafone, DIGI, NOWO, ou intermediários autorizados. As APIs de rede Open Gateway/CAMARA e os portais de cliente não constituem prova de acesso multioperadora a contratos de terceiros. Ensaiar apenas APIs documentadas em sandbox ou com conta/credenciais autorizadas. Não confundir portabilidade, vencimento de fatura ou fim de contrato com fidelização.
3. Ensaiar o leitor documental com faturas empresariais autorizadas de várias operadoras, mantendo a separação demo/real e sem Ollama. Corrigir eventuais erros; validar toda a origem de dados com revisão humana.
4. Apenas depois da validação comercial: preparar deployment isolado na VPS, autenticação, controlo de acessos, cifragem, auditoria, backups, retenção/supressão, lista de oposição persistente, testes de capacidade e segurança. Manter a API local privada até estes controlos estarem prontos.

## Continuidade

Ler este bootstrap primeiro. README.md preserva o texto original da v0.2 e não substitui as decisões acima. Consultar validacao_comercial.md, INVESTIGACAO.md, testes_v02.txt e resultado_real.json. Reexecutar python3 -m unittest -v em ambiente isolado com as dependências documentadas. Não voltar a investigar contratos públicos como se fossem a solução. Nenhuma das fontes identificadas entregou ainda uma amostra real. Não declarar o projeto resolvido comercialmente antes dessa validação.

## Checkpoint posterior — 27/11/2026

[Relatório de validação atualizado](VALIDACAO_20261127.md). Execução Ferrari 46078149824: 36/36 testes selecionados sem Ollama passaram em 4,587 s (22 motor + 14 documentos); português validado com tessdata_fast oficial isolado, sem instalação global. Testes fictícios; ambiente temporário removido. Pedidos de amostra autorizada de 100 empresas enviados efetivamente à StreamRoad e à DATA E, sem compromisso de compra. Estado: aguardar e validar resposta/amostra, sem instalar serviço persistente ou afirmar disponibilidade de dados privados. Open Gateway não fornece os campos contratuais pretendidos na documentação consultada. Próximo passo dependente de fonte/credenciais autorizadas e segurança de produção; não repetir os ensaios técnicos já aprovados salvo alteração de código ou ambiente.

## Checkpoint v0.3 — 27/11/2026

Código testado: d6a4173cb6aa3d1ce35c6b55fcc58a281743c58b. [Execução Ferrari 46078607328](https://github.com/martaxi-boss/VPS/actions/runs/46078607328), 50/50 testes selecionados sem Ollama aprovados (22 motor + 14 documentos + 14 piloto), 5,069 s, zero falhas/erros/saltos, 7 ficheiros verificados por hash Git. Artefacto 15235674099 inspecionado; processo exit 0 e pasta temporária removida. A versão 0.3 acrescenta autenticação do painel real em loopback, oposição persistente, importação CLI condicionada a manifesto privado de revisão/origem/validade com hash SHA-256, permissões POSIX e exclusão de oportunidades não elegíveis da interface real. O manifesto é uma declaração humana, não comprovação independente de direitos ou contratos. Ver [PILOTO_PRIVADO.md](PILOTO_PRIVADO.md). A versão 0.2 permanece recuperável no commit 6f3fbbc87097c67bdfd42f2a72900cdc102f2f02 (SHA256SUMS histórico). Nenhum dado real foi obtido ou importado; pesquisa Gmail dos fornecedores sem respostas encontradas nesta consulta. Sem instalação persistente, sem exposição pública. Falta fonte autorizada real, teste de faturas reais e controlos de produção, incluindo revogação/expiração após importação, segurança independente e backups/restauro.

## Checkpoint v0.4 — 27/11/2026

[Execução Ferrari 46079046984](https://github.com/martaxi-boss/VPS/actions/runs/46079046984): código 2265a73f121b12d291a506457befc47dcef9f64c, artefacto 15235684765 inspecionado; 59/59 testes aprovados em 5,133 s, 0 falhas/erros/saltos, 9 ficheiros verificados por hash, ambiente temporário removido. Licenças de lote associadas a contratos, bloqueio após expiração/revogação, eliminação de registos sem licença em vigor, preservação da oposição, auditoria agregada, backup cifrado autenticado e restauro isolado. O processo de revisão humana continua obrigatório; base ativa SQLite não cifrada por esta função, auditoria não inviolável, restauro não substitui produção e exige reconciliação de revogações/oposições posteriores; cópias externas e chave separada continuam a exigir operação autorizada. Ver OPERACAO_PRIVADA.md. Pré-verificação 46078888849 confirmou pasta exclusiva inexistente e autorização para a criar pelo sudo limitado ao comando verificado. Instalação privada submetida na execução 46079200393; resultado a confirmar. Não ativar serviço público nem carregar dados reais sem fonte autorizada. Nenhuma resposta dos fornecedores encontrada na última consulta Gmail.

## Instalação privada concluída — 27/11/2026

Código instalado: 2265a73f121b12d291a506457befc47dcef9f64c. Pasta exclusiva `/srv/projects/Telecom-Intelligence-Portugal`, permissões 0700, ambiente virtual próprio e tessdata português verificado. Primeira tentativa 46079200393: falhou no teste de arranque por sintaxe da string, conteúdo criado removido; segunda tentativa [46079288443](https://github.com/martaxi-boss/VPS/actions/runs/46079288443), artefacto 15236108845, resultado instalado=true e smoke_exit=0. Acesso anónimo HTTP 401, autenticado HTTP 200, loopback, PDF, backup AES-256-GCM e restauro verificados; escuta encerrada. [Leitura independente 46079419051](https://github.com/martaxi-boss/VPS/actions/runs/46079419051), artefacto 15236695182 inspecionado: código 6/6 hashes, dependências, OCR, permissões e launchers OK; SQLite real íntegra, 0 contratos, 0 grants, porta 8765 livre, ocupação aparente de ficheiros 63,1 MiB. Sem Ollama, sem serviço persistente, sem exposição pública, sem credenciais publicadas. Arranque sob pedido pelo proprietário autorizado; dados reais não foram carregados. A última pesquisa Gmail pelos fornecedores não encontrou respostas. Bloqueio comercial: fonte e permissão verificáveis, amostra real e API contratual autorizada por obter. Não confundir o piloto instalado e validado com certificação de produção, disponibilidade de contratos ou licença de prospeção. Antes de importar dados reais, validar direitos e exatidão, armazenamento protegido, política de retenção e cópias externas/chave separada, revisão de segurança e regras de comunicação comercial aplicáveis.

## Auditoria REA de capacidade e fontes — 27/11/2026

[Relatório](AUDITORIA_REA_20261127.md) e [execução Ferrari 46079686889](https://github.com/martaxi-boss/VPS/actions/runs/46079686889): importação de 10 000 contratos exclusivamente fictícios em 1,176 s; 6 000 oportunidades simuladas a 90 dias; pico RSS 80,9 MiB; SQLite íntegra; pasta temporária removida. A página HTML integral ocupa 3,8 MB, recomendando paginação antes de escalar o painel. Não foram efetuadas alterações ao piloto instalado ou à base real. Novas pistas: PF Consulting, Ecost (plataforma digital de telecomunicações anunciada para mais tarde, exploração dos dados restrita) e F3M, todas sem fornecimento contratual autorizado comprovado. A consulta Gmail não encontrou respostas dos fornecedores previamente contactados. Fonte real e licença continuam a ser o bloqueio comercial; não substituir por dados fictícios ou contratos públicos.

## Auditoria REA de adequação das fontes contratuais — 27/11/2026

[Relatório](AUDITORIA_FONTES_REA_20261127.md), [execução 46079960605](https://github.com/martaxi-boss/VPS/actions/runs/46079960605), artefacto 15236706584 inspecionado: 8/10 páginas públicas HTTP 200, 34/34 termos verificados nas oito acessíveis, LeadMarket 403 e BeNear URLError, sem tentativa de contornar acesso. HG Insights tem esquema contratual, mas cobre principalmente outsourcing ICT/GSI; licença MCP não permite alimentar base permanente. GlobalData tem catálogo global, sem cobertura portuguesa comprovada. Smart Profile confirma o método de recolha direta de datas contratuais no Benelux; Staples confirma campos análogos num formulário português de leads. Nenhuma prova de cedência autorizada de dados reais. Consulta Gmail sem respostas dos dois fornecedores inicialmente contactados; criados rascunhos novos para LeadMarket e BeNear, ainda não enviados. Não comprar nem integrar fornecedores sem amostra/licença verificável. Piloto VPS permanece inalterado.

## Recolha direta e APIs contabilísticas — 27/11/2026

[Relatório e modelo de recolha](RECOLHA_TITULAR_REA_20261127.md), [execução REA 46080295926](https://github.com/martaxi-boss/VPS/actions/runs/46080295926), artefacto 15237435644 inspecionado: 20/20 casos sintéticos em cinco operadoras, zero falsos positivos de datas de vencimento, cinco registos sintéticos revistos importados em base temporária e bloqueados após revogação. Moloni API de faturas de fornecedores (dois esquemas HTTP 200) e e-Fatura AT (manual público) não demonstram campos contratuais de fidelização; não integrar sem necessidade e autorização. Modelo de recolha direta por titular disponível, sem novo software. Não houve mudanças ao piloto instalado ou acesso aos contratos de produção. Gmail: nenhuma resposta encontrada dos fornecedores. Pedidos LeadMarket/BeNear mantidos em rascunho. Bloqueio continua a ser obtenção de contratos reais com prova e direitos de utilização.

## Engenharia reversa de especificações abertas — 27/11/2026

[Relatório](ENGENHARIA_REVERSA_APIS_REA_20261127.md) e [execução REA 46080584514](https://github.com/martaxi-boss/VPS/actions/runs/46080584514), artefacto 15236837084 inspecionado: quatro especificações abertas (TMF651/TMF637/TMF678 v4.0.0 e CAMARA SubscriptionStatus) verificadas e analisadas estruturalmente, 4/4, processo exit 0. TMF651 e TMF637 têm períodos contratuais genéricos mas nenhum campo inequívoco de fidelização nos modelos analisados; TMF678 contém datas de faturação/pagamento; CAMARA fornece apenas estado dos serviços móveis. Não foi demonstrada adoção ou acesso por operadores portugueses. Art. 122.º e 132.º da Lei 16/2022 sustentam a via documental nos casos abrangidos, não acesso a faturas de terceiros. Sem chamadas autenticadas, sem contratos privados descarregados, sem instalação/alterações à VPS. Gmail sem respostas dos fornecedores consultados. Integração só mediante fonte, especificação, conta autorizada e direitos comprovados; não criar novo software por mera existência de modelos públicos.
