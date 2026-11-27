# Recolha direta autorizada — validação REA, 27/11/2026

## Prova de execução

Pedido `telecom-rea-accounting-intake-20261127-r12`, commit de transporte 0e2fe1206d46d8faa275173cce45555235e6bee4. [Execução 46080295926](https://github.com/martaxi-boss/VPS/actions/runs/46080295926), artefacto 15237435644. ZIP exterior e interior verificados por CRC; report.json completed; logs END_TO_END=PASS; REA capture_process_scenario; processo exit 0 e pasta temporária removida. Gate automático not_certified (assinatura técnica apenas). Saída efetiva do processo inspecionada. Código instalado 2265a73f121b12d291a506457befc47dcef9f64c conferido pelos hashes do manifesto.

## Resultado

20/20 casos sintéticos aprovados (quatro por MEO, NOS, Vodafone, DIGI e NOWO): fatura sem data contratual, data explícita, datas contraditórias e texto sem fidelização. Zero falsos positivos de datas de vencimento. A data explicitamente extraída permanece declarada até revisão humana; uso comercial inicial não. O ensaio simulou cinco linhas revistas e aprovadas com manifesto de origem e licença, numa base temporária em modo real (apenas fixtures, identificadores sintéticos); confirmou cinco oportunidades na janela 31–60 dias, bloqueio de lote sem aprovação e bloqueio das cinco oportunidades após revogação. Não acedeu nem escreveu na base real de produção. Sem documentos reais de clientes ou garantia de cobertura dos formatos reais de cada operadora. O texto "sem fidelização" não é convertido em data e o radar atual não distingue essa situação de uma data desconhecida.

## Fontes contabilísticas examinadas

- [Moloni supplierInvoices/getAll](https://www.moloni.pt/dev/documents/supplier-invoices/getall/) e [getOne](https://www.moloni.pt/dev/documents/supplier-invoices/getone): ambas HTTP 200 na VPS, 10/10 termos esperados presentes (company_id, expiration_date, supplier_id, entity_vat, net_value; expiration_date, notes, maturity_date_days, products, entity_vat). Nenhum campo específico de fidelização demonstrado. expiration_date é campo do documento contabilístico, não uma data contratual. A empresa autorizada pode disponibilizar faturas de fornecedores; não implica direitos de prospeção.
- [Manual e-Fatura, AT, outubro de 2025, p. 4](https://info.portaldasfinancas.gov.pt/pt/apoio_ao_contribuinte/Outras_entidades/Suporte_tecnologico/Webservice/e_Fatura/Documents/Comunicacao_dos_elementos_dos_documentos_de_faturacao_aspetos_gerais.pdf): descreve consulta de faturas associadas ao contribuinte autenticado, mediante certificado do produtor de software. Não é uma base aberta de terceiros, nem foi demonstrado um campo de fidelização. Não executar chamadas autenticadas ou instalar conectores sem necessidade e autorização.
- [MEO fatura interativa](https://www.meo.pt/isites/ajuda-e-suporte/Paginas/fatura-interativa.aspx): exemplo ilustrativo, página HTTP 410 na VPS; consultável por pesquisa web. [NOS ajuda](https://www.nos.pt/ajuda/a-minha-conta/faturas-e-pagamentos/as-minhas-faturas/como-ler-minha-fatura): HTTP 200, termos de fatura, pagamento e mensalidades presentes. A documentação pública não entrega contratos individuais.

## Procedimento de recolha para empresas participantes

Objetivo: permitir que o titular autorizado disponibilize exclusivamente os campos de telecomunicações necessários para diagnóstico/renovação; não solicitar credenciais, extratos bancários, tráfego, números pessoais ou faturas de terceiros. O participante deve conhecer o responsável, a finalidade, o prazo de conservação, os destinatários e os direitos; a autorização para análise não implica autorização para marketing ou transmissão a terceiros. Confirmar os requisitos legais aplicáveis e a identidade/legitimidade do representante antes de processar dados. Não publicar formulários de produção antes de definir esses elementos.

Modelo TXT local (preencher apenas informação confirmada; campos em branco se desconhecidos):

```text
Empresa:
NIPC:
Operador atual:
Servicos contratados:
Mensalidade atual:
IVA:
Inicio da fidelizacao:
Fim do periodo de fidelizacao:
Encargos por cancelamento antecipado:
Data de referencia do encargo:
```

Utilizar valores explícitos e a data do documento comprovativo. Não preencher fim de fidelização com vencimento da fatura, fim de promoção ou fim estimado do contrato. Registar, separadamente, se não existe fidelização, se a data está ausente ou se há versões contraditórias. Pedir apenas o excerto indispensável da fatura/contrato autorizado, ocultando referências de pagamento e dados desnecessários. O leitor existente devolve rascunho e referências de evidência; não concede permissões nem escreve automaticamente na base.

No ambiente privado da instalação, o operador autorizado pode executar `./telecom.sh extract /caminho/privado/declaracao.txt --csv-rascunho /caminho/privado/rascunho.csv`. Rever titular, contrato, dimensão, data, prova e direitos; completar apenas campos demonstrados. A importação real exige manifesto de revisão com hash do CSV e validade, conforme PILOTO_PRIVADO.md e OPERACAO_PRIVADA.md. Manter a oposição e a revogação de permissões. Nenhum dado real no GitHub público.

## Estado comercial

Pesquisa Gmail dos quatro fornecedores nesta intervenção sem respostas. Pedidos StreamRoad/DATA E enviados anteriormente; rascunhos LeadMarket/BeNear mantidos, não enviados nesta intervenção. O trabalho técnico comprovou o fluxo de recolha, não a existência de uma carteira nacional nem a disponibilidade de uma amostra autorizada. A base real permanece sem contratos importados por esta intervenção. Não foram instalados componentes ou modificados serviços da VPS.
