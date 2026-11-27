# Validacao comercial - 27/11/2026

Objetivo: empresas privadas portuguesas de todas as dimensoes; dados de contratos atuais de telecomunicacoes, nao contratacao publica.

## Evidencia externa consultada

| Fonte | Confirmado na documentacao | Nao confirmado |
|---|---|---|
| [Smart Profile / Orange](https://smartprofile.io/success-story/success-story-orange/) | Fornecedor atual e data de fim de contrato de empresas belgas, integracao CRM; informacao relevante para mais de 46% dos alvos identificados. | Portugal, cobertura de microempresas, preco e disponibilizacao de amostra. Os 46% nao sao a taxa de datas confirmadas. |
| [StreamRoad](https://streamroad.pt/servicos-comerciais/) | Base de 20 mil maiores empresas em Portugal, infraestrutura instalada, qualificacao TIC. | Datas de fidelizacao, mensalidades, microempresas, API/licenca de exportacao. |
| [eInforma](https://www.einforma.pt/faqs) | Licenca de dados empresariais com finalidade comercial definida; restricoes de cessao/revenda. | Datas de fidelizacao e mensalidades. |
| [RevaliQ](https://www.revaliq.pt/) | Amostra gratuita de base B2B e lista de campos empresariais anunciados. | Datas de fidelizacao nao constam da lista. |
| [Ontel](https://ontel.pt/empresas/) | Formulario com operador, data aproximada, valor mensal, servicos e faturas opcionais, para analise e resposta ao pedido empresarial. | Cedencia dos dados a terceiros para prospecao. Nao se deve presumir tal autorizacao. |
| [DATA E](https://www.datae.pt/pt/barometro-telecomunicacoes-empresas) | Estudos do mercado empresarial e amostras segmentadas. | Venda de contratos individualizados por NIPC. |
| [ANACOM](https://anacom.pt/render.jsp?contentId=1459481) | Data de termino da fidelizacao e encargos de cessacao na faturacao abrangida pelas regras aplicaveis. | Disponibilidade de todas as faturas empresariais sem autorizacao. |
| [Telecom Expenses](https://github.com/Enterprise-DNA-OS/telecom-expenses-for-claude-code) | Projeto MIT com inventario, faturacao e renovacoes; importacao de exportacoes. | Fonte contratual portuguesa; nao executado. |
| [Invoice2data](https://github.com/invoice-x/invoice2data) / [Docling](https://github.com/docling-project/docling) | Projetos publicos de tratamento documental. | Precisao em faturas empresariais portuguesas, a testar com documentos autorizados; nao integrados. |

## Teste que falta: amostra real

Solicitar uma amostra de 100 **empresas privadas** (40 micro, 30 pequenas, 20 medias, 10 grandes) a um fornecedor com recolha personalizada. Se nao conseguir as quatro dimensoes, exigir amostras e coberturas separadas. A prioridade de contacto proposta e StreamRoad, DATA E e um fornecedor de qualificacao de PME; pedir tambem a Smart Profile confirmacao de cobertura em Portugal. Uma base de contactos sem datas nao serve como prova de viabilidade. Nao adquirir dados antes da verificacao.

Campos indispensaveis: empresa, NIPC, contacto comercial geral quando disponivel, localidade, operadora atual, servicos, mensalidade recorrente (IVA), inicio/fim da fidelizacao, encargo e data de referencia, data e metodo da verificacao, origem, direitos de utilizacao, estado de oposicao.

Perguntas ao fornecedor: cobertura por dimensao e setor; recolha e licenca; direito de prospecao e canais permitidos; atualizacao e alteracoes; possibilidade de amostra anonimizada inicial e amostra identificada autorizada; API/CSV e esquema; custo por registo validado; procedimento de retificacao, supressao e oposicao. Nao pedir credenciais, dados de pessoas singulares nem acesso a sistemas privados de terceiros.

## Criterios de aceitacao propostos (nao resultados)

- 100 empresas unicas e privadas com origem e direitos documentados; nenhum contrato publico usado para preencher a amostra.
- Pelo menos 80% com operador e data de fim comprovada, contabilizando campos vazios no denominador; limiar inicial proposto, nao garantia nem requisito dado pelo utilizador.
- Verificacao independente e autorizada de 20 registos: pelo menos 19 com data exata e operadora corretas; reportar a dimensao e os vieses da amostra.
- Informar percentagens de mensalidades, servicos e encargos realmente comprovados; nunca preencher lacunas por previsao.
- Obter custo por oportunidade validada e prazo de atualizacao. O investimento depende da margem comercial esperada, nao apenas da quantidade de registos.
- Importar primeiro sem `--commit` e so depois gravar na base real.

O presente prototipo nao realizou este teste comercial: base real com zero contratos. As paginas dos fornecedores foram consultadas via pesquisa web; as tentativas de resolucao DNS direta no ambiente de codigo para github.com, streamroad.pt e www.einforma.pt falharam. Nao foram enviados pedidos, compradas bases, obtidas credenciais nem acedidos sistemas privados. A amostra de 100 registos incluida e estritamente ficticia.
