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
