# Auditoria REA — 27/11/2026

## Prova de execução
Pedido Ferrari `telecom-rea-capacity-sources-20261127-r10`, commit de transporte 68647b7e80b22467a53c4c5c84c125727ff8dcb4, [run 46079686889](https://github.com/martaxi-boss/VPS/actions/runs/46079686889), artefacto 15236209238. ZIP exterior e interior abertos, CRC sem erros, report.json status completed, logs com FERRARI_SKILL_JOB_STATUS=completed e FERRARI_SKILL_END_TO_END=PASS. Ferramenta REA original privada capture_process_scenario, rea-agents 6.8.0, evidence_id ev_07c2f5cf0eb76555ab85433ebb9f9b4db396146983664d9c836d96268d9dc8ba. Gate automático not_certified (assinatura técnica apenas); conteúdo e saída do processo inspecionados. Código instalado 2265a73f121b12d291a506457befc47dcef9f64c conferido pelos hashes do manifesto. Processo de capacidade exit 0 e pasta temporária removida. Não alterou a base real, não instalou componentes, nem iniciou servidor persistente.

## Ensaio de capacidade (dados exclusivamente sintéticos)

| Medição | Resultado |
|---|---:|
| Contratos demo importados | 10 000 |
| Elegíveis a 0–90 dias | 6 000 |
| Importação | 1,176 s |
| Listagem | 0,369 s |
| Consulta MEO/0–30 dias | 0,430 s, 500 registos |
| Exportação filtrada | 0,014 s |
| Geração HTML integral | 0,261 s |
| HTML integral | 3 827 122 bytes |
| Base de teste | 2 535 424 bytes |
| Pico RSS processo de teste | 80,9 MiB |
| SQLite integrity_check | ok |

Janelas sintéticas: 0–30 2000, 31–60 2500, 61–90 1500, >90 1500; passado, sem data, por confirmar, desatualizado e bloqueado 500 cada. Os valores medem uma execução isolada na VPS, não uma previsão de carga simultânea, capacidade de produção nem disponibilidade de 10 mil contratos reais. A página integral produz 3,8 MB de HTML para 10 mil linhas: paginar antes de utilização em escala no navegador móvel. Não foi testada interação gráfica a esta escala.

## Documentação pública e potenciais parceiros

REA HTTPS (apenas páginas públicas): NOS Empresas, Vodafone Empresas, DIGI FAQ, PF Consulting e Ecost HTTP 200; página MEO de cancelamento HTTP 410 na VPS, embora a documentação seja acessível na pesquisa web. Nenhuma API de contratos autenticada foi consultada.

- [MEO](https://www.meo.pt/suporte/cancelamento-antecipado-contrato): titular pode obter informação contratual em my MEO/my MEO Empresas e na fatura detalhada.
- [NOS Empresas](https://www.nos.pt/empresas/profissionais-pequenas/ajuda): documentação de consulta de contrato/fidelização. [Tutorial NOS](https://forum.nos.pt/gestao-de-conta-82/como-consultar-o-periodo-de-fidelizacao-na-my-nos-43457): data e encargo na conta/fatura do titular.
- [Vodafone Empresas](https://ajuda.vodafone.pt/business/perguntas-relacionadas/onde-posso-consultar-os-meus-contratos-de-permanencia): contratos na área de cliente e data/encargos no detalhe da fatura.
- [DIGI](https://www.digi.pt/perguntas-frequentes/produto/ha-periodo-de-fidelizacao-na-digi): condições gerais públicas de duração, não dados de contratos individuais. [Oferta de fibra](https://www.digi.pt/net/): possibilidade de adesão sem fidelização mediante custo de instalação. Não calcular uma data real a partir da oferta geral.
- [NOWO](https://www.nowo.pt/area-de-cliente/): gestão de serviços/documentos da conta; página verificada por pesquisa web, não incluída no teste REA.
- [PF Consulting](https://www.pfconsulting.pt/), [termos](https://www.pfconsulting.pt/termos-condicoes): auditoria e gestão de contratos MEO/NOS/Vodafone, comercial@pfconsulting.pt. Potencial parceiro de recolha autorizada, sem oferta comprovada de base de dados de terceiros.
- [Ecost](https://ecost.ai/sobre-nos), [contactos](https://ecost.ai/contactos), [consultoria](https://ecost.ai/consultoria-reducao-custos): análise de contratos/faturas e monitorização de custos. Anuncia 110+ clientes e 17653 faturas processadas em conjunto nas suas áreas, não contagens específicas de telecom. A [página comercial](https://ecost.ai/?p=8880) indica telecomunicações na plataforma em breve; [termos de 07/09/2026](https://ecost.ai/termos-condicoes) centram a plataforma digital em energia e restringem exploração comercial dos dados. Não presumir API ou cedência de dados telecom. Contacto geral@ecost.pt. Só parceria específica autorizada.
- [F3M](https://www.f3m.pt/pt/servicos/auditorias): análise de faturas de telecomunicações para organizações de várias dimensões. Possível parceria, não base comercial demonstrada.

Não foram enviados novos pedidos nesta intervenção, não houve compra ou compromisso. A consulta Gmail não encontrou respostas da StreamRoad/DATA E. O projeto continua sem amostra contratual real e sem API de fidelização empresarial autorizada. Priorizar a confirmação de fontes e direitos, e não novos componentes de software sem necessidade.
