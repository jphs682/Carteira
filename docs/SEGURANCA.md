# Arquitetura de segurança — Carteira

**Estado:** requisitos e controles-alvo; ainda não implementados na aplicação Java.

## Objetivo
Proteger dados pessoais, fotografias, PDFs e credenciais contra exposição acidental, acesso não autorizado, malware comum e perda de dados. Não há promessa de proteção absoluta contra root comprometido, malware com controle da sessão ou acesso físico enquanto o volume estiver desbloqueado.

## Autenticação
- Senhas derivadas com Argon2id e salt único.
- Parâmetros calibrados para o computador-alvo e armazenados com o hash.
- Limitação progressiva de tentativas.
- Bloqueio por inatividade e logout explícito.
- Mensagens que não revelem se um login existe.
- Nunca registrar senhas, tokens ou segredos.

## Criptografia e chaves
- Banco integralmente criptografado em repouso.
- Chave mestra aleatória e independente da senha de login.
- Proteger chave por serviço de segredos do sistema operacional ou senha de recuperação robusta.
- Não armazenar chave junto ao banco em texto puro.
- Documentar recuperação após perda/troca do computador.
- Perda de todas as cópias válidas da chave implica perda de acesso.

A biblioteca/driver JDBC exige prova de conceito de criptografia, licença, distribuição e recuperação. SQLite JDBC comum não deve ser presumido criptografado.

## Arquivos
- Dados fora do repositório, em diretório privado.
- Permissões POSIX restritivas (0700 para diretórios e 0600 para arquivos, quando aplicável).
- Fotos e backups protegidos por criptografia, não apenas permissões.
- PDFs exportados tratados como dados pessoais.
- Temporários com nomes imprevisíveis e remoção ao final.

## Processo LaTeX
- Desabilitar shell-escape.
- Executar sem privilégios.
- Diretório temporário isolado e somente com arquivos necessários.
- Sem rede, banco ou acesso às chaves.
- Limites de tempo, memória e saída.
- Validar entradas, escape de caracteres e nomes de arquivos.
- Limpar temporários mesmo em caso de falha.
- Avaliar Bubblewrap ou equivalente e testar a política real.

## Logs e auditoria
Registrar eventos operacionais essenciais sem CPF, endereço, foto, dados integrais, senha, chave ou conteúdo de PDF. Sanitizar exceções e caminhos, proteger logs e limitar retenção.

## Backup e restauração
Backups criptografados com recuperação independente, verificação de integridade, procedimento documentado e testes em ambiente separado. Não substituir a base atual antes de validar restauração.

## Critérios de validação
- Banco fechado sem dados legíveis em claro.
- Chave incorreta impede acesso.
- Permissões restritivas verificadas.
- Logs sem dados pessoais.
- Processo LaTeX sem rede/acesso indevido.
- Backup restaurado em ambiente limpo.
- Segredos e dados reais ausentes do Git.

## Estado atual
O legado documenta armazenamento fora do clone e permissões restritivas. Isso não equivale a criptografia. Autenticação Java, banco criptografado, gestão de chaves, fotos criptografadas, isolamento e backup protegido permanecem planejados.
