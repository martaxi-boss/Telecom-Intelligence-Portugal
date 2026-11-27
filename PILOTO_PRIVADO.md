# Piloto privado v0.3 — validado com dados sintéticos
Empresas privadas portuguesas; sem Ollama. Histórico v0.2 e SHA256SUMS verificáveis no commit 6f3fbbc87097c67bdfd42f2a72900cdc102f2f02.

- Oposição persistente por NIPC; uma reimportação não a apaga. CLI opposition regista antes da importação.
- Base real POSIX privada 0600; usar pasta privada 0700, dono dedicado.
- Painel real exige token privado e loopback. Mostra/exporta apenas oportunidades verificadas nos próximos 90 dias depois das exclusões. Usar exclusivamente túnel SSH autorizado; não publicar via HTTP.
- Manifesto JSON privado obrigatório para importação real CLI; SHA-256, revisão humana, finalidade, permissão e validade. Não equivale a prova independente de licitude. Relatório agregado não divulga registos.
- CLI não ativa Ollama.
- Ainda sem fonte contratual confirmada, sem amostra real.

## Operação
Guardar CSV autorizado e manifesto fora do Git. Campos JSON: csv_sha256, source, permission_reference (igual a referencia_permissao no CSV), purpose (prospecao_b2b_telecom_pt), reviewed_by, review_date, expires_on, approved (booleano, false até aprovação). Executar `python3 intake.py /pasta-privada/lote.csv /pasta-privada/manifest.json`.

`python3 app.py --mode real --db /pasta-privada/contratos.db import /pasta-privada/lote.csv --manifest /pasta-privada/manifest.json` primeiro sem --commit; só depois de aprovação com --commit.
Gerar token no servidor, fora de Git e sem imprimir em logs: `umask 077; python3 -c 'import secrets; print(secrets.token_urlsafe(32))' > /pasta-privada/auth`. Iniciar `python3 app.py --mode real --db /pasta-privada/contratos.db serve --auth-file /pasta-privada/auth`. Utilizador telecom, senha = token; apenas por túnel SSH. Não expor na internet.
Oposição: `python3 app.py --mode real --db /pasta-privada/contratos.db opposition NIPC --reference REFERENCIA_PRIVADA`.

Antes de produção: revisão independente de segurança; controlo de validade e revogação de lotes já importados, retenção/supressão, auditoria, backups cifrados e restauro, direitos e exatidão das fontes. Esta é uma versão de piloto local, não uma certificação de produção. Não guardar dados reais no repositório público.


Validação: 50/50 testes selecionados na VPS, execução 46078607328; nenhum dado real ou instalação persistente. Ver VALIDACAO_20261127.md.
