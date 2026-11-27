# Operação privada v0.4 — validado com dados sintéticos

Licenças associadas a cada contrato importado. Sem revisão de lote, licença em vigor e não revogada, os contratos reais não entram no radar. Importações reais anteriores sem metadados ficam bloqueadas até revisão documentada. Não reativar uma referência revogada.

Manutenção: executar `python3 operations.py revoke /pasta-privada/data.db --permission REFERENCIA`, e `python3 operations.py purge /pasta-privada/data.db` para eliminar registos expirados/revogados/sem revisão. Os registos de oposição e revogação permanecem. A eliminação SQLite não equivale a eliminação de cópias antigas ou suportes físicos. Auditoria agregada local, sem NIPC/nomes; não é um log inviolável.

Backup cifrado autenticado AES-256-GCM (dependência cryptography em ambiente virtual isolado). `python3 operations.py generate-key /pasta-privada/backup.key` apenas uma vez; chave de 32 bytes com permissões 0600, nunca publicar/mostrar. Guardar uma cópia segura da chave separadamente do backup e do servidor. `python3 operations.py backup /pasta-privada/data.db /pasta-privada/backup.enc --key-file /pasta-privada/backup.key`. `python3 operations.py restore-check /pasta-privada/backup.enc /pasta-privada/restore-review.db --key-file /pasta-privada/backup.key`. Restauro apenas para novo ficheiro, sem substituir produção; reconciliar revogações, oposição, validade e retenção atuais antes de qualquer promoção. Limite de 64 MiB no piloto. Chave e cópias locais não substituem backup externo; base ativa não é cifrada por esta função.

Sem Ollama; sem portas públicas; sem dados reais até validação de fonte autorizada. Os testes são sintéticos. Não instalar globalmente.


59/59 testes aprovados na VPS, incluindo backup e restauro, sem Ollama: execução 46079046984. Ver relatório de validação. Testes não certificam uso de dados reais ou produção pública.

## Instalação real (on-demand)

Pasta `/srv/projects/Telecom-Intelligence-Portugal` criada e verificada em 27/11/2026. Aceder apenas como operador SSH autorizado. `./telecom.sh report` para relatório agregado, `./run-panel.sh` para iniciar painel em 127.0.0.1:8765; acesso por túnel SSH autorizado, sem proxy público. Token e chave gerados localmente em private/ com permissões privadas; não enviar para GitHub/logs. Usar `./venv/bin/python source/operations.py` para operações de manutenção documentadas, indicando os caminhos privados. Base vazia, backup inicial cifrado verificado, não há serviço residente. O painel deve ficar desligado quando não utilizado. Confirmar segregação de utilizadores, proteção de armazenamento, cópia externa e chave separada antes de dados reais. Ver VALIDACAO_20261127.md.
