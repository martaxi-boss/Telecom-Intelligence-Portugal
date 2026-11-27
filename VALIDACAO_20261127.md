# Validação técnica e comercial — 27/11/2026

## Escopo
Empresas privadas portuguesas de todas as dimensões, sem contratos públicos como substituto; sem Ollama; sem instalação global ou exposição do painel/API.

## Pré-validação executada na VPS
- Código de referência: `6f3fbbc87097c67bdfd42f2a72900cdc102f2f02`.
- [Ferrari / REA, execução 46077817448](https://github.com/martaxi-boss/VPS/actions/runs/46077817448): conclusão success; artefacto 15236031734 consultado; processo terminou com código 0.
- Python 3.12.3, 7/7 ficheiros obtidos do commit e verificados pelo hash Git, 22/22 testes do motor em 0,924 s.
- Importação CSV demo: 100 válidos, 100 gravados, 0 erros. Base real temporária: 0 registos.
- Janelas demo: 20 (0–30), 25 (31–60), 15 (61–90), 15 (>90), 5 passados, 5 sem data, 5 por confirmar, 5 desatualizados, 5 bloqueados. Micro/pequenas/médias/grandes: 40/30/20/10.
- API HTTP local e exportação fazem parte dos testes aprovados. Nenhum servidor persistente, credencial ou dado de terceiros. Pasta temporária removida, confirmado pelo processo.
- Tesseract existente; pypdf, pypdfium2, Pillow e reportlab ausentes no Python utilizado. Os 17 testes documentais não foram executados nesta primeira passagem.
- [Segundo ensaio documental isolado](https://github.com/martaxi-boss/VPS/actions/runs/46077942069): submetido; resultado ainda não confirmado na redação inicial deste relatório. Ambiente virtual descartável, sem instalação global nem modelo de IA.

## Conectividade pública a partir da VPS
GitHub raw, StreamRoad, DATA E e Smart Profile: HTTP 200. Página MEO Open Gateway no caminho /empresas/solucoes/solucoes-digitais/meo-open-network-apis: HTTP 410. Não é uma falha de autenticação nem prova de acesso contratual. A ligação às páginas públicas não valida APIs comerciais.

## APIs das operadoras
[MEO Open Network APIs](https://www.meo.pt/empresas/solucoes/meo-open-network-apis) e [comunicado conjunto MEO/NOS/Vodafone](https://institucional.meo.pt/media/comunicados/2026/outubro/operadoras-lancam-apis-de-rede-para-combater-a-fraude-e-reforcar-a-confianca-digital): APIs de rede, autenticação e antifraude; nenhum endpoint de fidelização empresarial identificado na documentação pública consultada. DIGI/NOWO: sem API contratual autorizada validada. Não foram efetuadas chamadas autenticadas, testes a sistemas reservados ou importações de contratos reais. Não implementar conectores de rede irrelevantes ao objetivo.

## Fontes comerciais
- [StreamRoad](https://streamroad.pt/servicos-comerciais/): qualificação comercial TIC e base das 20 mil maiores empresas; cobertura de pequenos negócios, datas de fidelização e licença por confirmar.
- [DATA E — Barómetro](https://www.datae.pt/pt/barometro-telecomunicacoes-empresas) e [Estudos Ad-hoc](https://www.datae.pt/pt/estudos-ad-hoc): estudos empresariais de telecomunicações e capacidade de recolha personalizada. Não confirma venda de dados individualizados. [Metodologias de recolha](https://www.datae.pt/pt/estudos-de-mercado): entrevistas telefónicas, presenciais e online.
- Foram preparados dois rascunhos privados de pedidos de amostra para StreamRoad e DATA E. Não enviados nesta etapa, não efetuada compra ou contratação. Os pedidos solicitam amostra inicial anonimizada e, se disponível, amostra identificada autorizada de 100 empresas (40/30/20/10), origem, direitos, cobertura, preço, CSV/API, datas comprovadas e procedimento de oposição.
- A amostra real permanece por obter. Não existe acesso comercial contratado ou confirmado.

## Gate de implementação
O motor comercial passou no ensaio VPS, mas não há autorização/fonte real validada nem implementação de produção. Antes de qualquer serviço persistente: validar amostra e licenças, qualidade documental com documentos autorizados, autenticação, controlo de acessos e segurança. Repositório público: guardar apenas código e resultados sintéticos, nunca dados reais ou credenciais. Ver BOOTSTRAP.md e validacao_comercial.md.


## Atualização: validação documental e pedidos efetivamente enviados

- [Segundo ensaio 46077942069](https://github.com/martaxi-boss/VPS/actions/runs/46077942069): artefacto 15235593034 inspecionado. Python e dependências instalados num ambiente virtual temporário; 33 testes passaram (22 do motor + 11 documentais), 1,201 s. Tesseract tinha apenas eng e osd; faltava por. Ambiente temporário removido. As duas páginas MEO alternativas devolveram HTTP 410 na VPS, sem prova de falha de autenticação ou de acesso a contratos.
- [Terceiro ensaio 46078149824](https://github.com/martaxi-boss/VPS/actions/runs/46078149824): artefacto 15234948576 inspecionado. Commit de referência 6f3fbbc87097c67bdfd42f2a72900cdc102f2f02; quatro ficheiros de código/testes verificados por hash Git. Modelo oficial tessdata_fast por (commit 65727574dfcd264acbb0c3e07860e4e9e9b22185, blob e9f373e95c66b4bf557c263721ef31f78e5bc301, 1.982.756 bytes; SHA-256 c4932b937207a9514b7514d518b931a99938c02a28a5a5a553f8599ed58b7deb) validado e utilizado através de TESSDATA_PREFIX numa pasta descartável. Dependências testadas: pypdf 6.21.4, pypdfium2 5.15.2, Pillow 12.3.0, reportlab 4.5.1 e charset-normalizer 3.5.3. **36/36 testes relevantes aprovados em 4,587 s; 0 falhas, 0 erros, 0 saltados na suíte selecionada.** Inclui 22 do motor e 14 documentais, incluindo JPEG, PNG e PDF digitalizado em português. Os três testes históricos do conector semântico Ollama foram deliberadamente excluídos. Ambiente descartável removido; nenhum serviço persistente ou instalação global. Testes sintéticos, não validação com faturas reais.
- Os pedidos comerciais à StreamRoad e à DATA E foram enviados pelo Gmail, com estado SENT confirmado. Endereços publicados nos sites institucionais: geral@streamroad.pt e datae@datae.pt. Sem compromisso de compra. Solicitaram amostra inicial anonimizada e eventual amostra autorizada de 100 empresas privadas, cobertura por dimensão, operador, fidelização comprovada, mensalidade, origem, permissões, formato CSV/API e custo. Respostas e amostras ainda não recebidas nesta validação. Não publicar mensagens privadas ou dados contratuais no repositório público.
- Fonte contratual e acesso profissional continuam por validar. A documentação oficial MEO identifica cinco famílias de APIs de rede: verificação de número, troca de SIM, localização, estado e identificador do dispositivo. Nenhuma anuncia fim de fidelização empresarial. Não foi realizado teste autenticado sem credenciais autorizadas.
- Estado final desta etapa: motor e OCR português testados na VPS sem Ollama; ainda não houve instalação persistente nem utilização comercial. Próximo gate: receber amostra/licença, validar os campos e a qualidade, e só então prosseguir com deployment privado e controlos de produção.

## Validação v0.3 — piloto privado

- Código d6a4173cb6aa3d1ce35c6b55fcc58a281743c58b; [execução 46078607328](https://github.com/martaxi-boss/VPS/actions/runs/46078607328), conclusão success, artefacto 15235674099. Saída REA reconstruída dos dois frames e inspecionada: `COUNTS 50 0 0 0`, 5,069 s, exit 0, temp_removed=true. Sete ficheiros verificados por hash Git. Primeiro ensaio sem dependências opcionais: 36 testes em 1,539 s, todos OK. Segundo ensaio com venv e OCR português: 50 testes, todos OK. Inclui os 14 novos testes de autenticação, oposição, ficheiros privados e manifesto de revisão. Os três testes semânticos históricos de Ollama não foram executados. Ambiente temporário removido, nenhum serviço persistente.
- Novas funcionalidades: autenticação e filtro comercial da interface real, proteção de ficheiro SQLite POSIX, oposição persistente mesmo após reimportação, revisão de origem/licença/validade vinculada ao SHA-256 do lote. Ver PILOTO_PRIVADO.md. Não constitui certificação de segurança, licitude, exatidão dos dados nem acesso a APIs. Controlo de expiração/revogação dos lotes já importados e restantes medidas de produção por concluir.
- Consulta Gmail dos dois fornecedores: nenhuma resposta encontrada nesta etapa. Não existe amostra real. Próximo teste comercial exige dados/autorizações fornecidos por terceiros; não substituir por estimativas ou contratos públicos.

## Validação v0.4 — ciclo de vida e backups

[Execução 46079046984](https://github.com/martaxi-boss/VPS/actions/runs/46079046984), artefacto 15235684765 inspecionado; commit 2265a73f121b12d291a506457befc47dcef9f64c. `COUNTS 59 0 0 0`, 5,133 s, exit 0 e temp_removed=true. 9 ficheiros verificados. Inclui os 50 testes anteriores e 9 testes de ciclo de vida: licença obrigatória, expiração, revogação, registos antigos sem revisão bloqueados, purge preservando oposição e revogação, auditoria agregada, AES-256-GCM/restauro/rejeição de adulteração, chave errada e permissões. Versões testadas: cryptography 47.0.0, cffi 2.1.1, pycparser 3.12, pypdf 6.21.4, pypdfium2 5.15.2, Pillow 12.3.0, reportlab 4.5.1 e charset-normalizer 3.5.3. Sem Ollama, testes sintéticos. Pré-verificação VPS 46078888849: utilizador 1000, pasta /srv/projects/Telecom-Intelligence-Portugal inexistente, 32,06 GiB livres, porta 8765 livre; verificação sudo do comando específico de criação da pasta retornou autorizado. Instalação privada submetida em 46079200393, ainda sem conclusão nesta atualização. Não equivale a fonte real validada ou auditoria independente.
