# Modelo de ameaças — Carteira

## Ativos

- Dados cadastrais e documentos identificadores de associados.
- Fotografias.
- PDFs e arquivos LaTeX temporários.
- Chaves de criptografia futuras e cópias de segurança.
- Modelos institucionais.

## Ameaças consideradas

| Ameaça | Consequência | Mitigação / estado |
|---|---|---|
| Commit acidental de dados | Exposição pública | .gitignore, separação de diretórios e revisão antes de commit |
| Outro usuário local ler arquivos | Exposição de dados | Permissões 0700/0600 |
| Caminho de foto malicioso | Leitura fora da pasta de fotos | Validação de nome, extensão, arquivo regular e symlink |
| Dados malformados ou IDs repetidos | Saída incorreta | Validação do JSON e IDs |
| Compilação TeX maliciosa | Execução de comandos / acesso indevido | Não usar shell escape; sandbox ainda pendente |
| Furto/perda do computador | Exposição dos arquivos | Criptografia de disco recomendada; criptografia da aplicação pendente |
| Malware na mesma conta ou administrador | Acesso aos dados em uso | Fora da proteção das permissões POSIX; defesa adicional pendente |
| Perda ou corrupção | Indisponibilidade dos dados | Backup criptografado e restauração testada, pendentes |

## Fora do escopo atual

A aplicação atual não protege contra malware com acesso à conta do usuário, administrador/root, comprometimento do kernel, captura de tela, cópias feitas pelo operador ou acesso físico a um disco não criptografado.

## Regras operacionais

1. Não usar dados reais em ambientes de teste.
2. Não registrar CPF, RG, endereço, nome, foto ou conteúdo de carteirinha em logs.
3. Não sincronizar diretórios privados com serviços públicos.
4. Manter criptografia de disco e bloqueio de sessão no sistema operacional.
5. Fazer backup criptografado e testar restauração antes de confiar no backup.
6. Rever permissões e conteúdo do Git antes de cada publicação.
