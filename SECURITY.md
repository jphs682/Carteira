# Política de segurança — Carteira

O Carteira gera carteirinhas de associados. Não é um sistema administrativo geral.

## Dados que não podem ir para o GitHub

Nunca versionar dados reais de associados, fotos, documentos PDF, arquivos LaTeX gerados, banco de dados, backups, senhas, chaves ou arquivos de configuração secretos. O repositório é público.

O arquivo data/associados.old.json é um exemplo legado e não deve ser usado como base de dados de produção. Não reutilize os dados de demonstração como dados reais.

## Execução local

- Mantenha dados e saídas fora do clone do repositório.
- Use uma conta Linux pessoal sem privilégios administrativos para executar a aplicação.
- Não exponha o servidor web na rede. Quando a interface web local for implementada, o bind padrão deverá ser exclusivamente 127.0.0.1.
- Não execute comandos LaTeX com shell escape habilitado.
- Não execute a aplicação com sudo.
- Mantenha o sistema operacional e os pacotes atualizados.

## Reportar vulnerabilidade

Não publique dados pessoais, credenciais, chaves ou detalhes exploráveis em issues públicas. Para comunicar um problema, entre em contato privadamente com o mantenedor do repositório.

## Limites conhecidos

O armazenamento em diretório privado com permissões POSIX reduz exposição acidental, mas não equivale a criptografia. Um invasor com acesso à conta Linux, privilégios de administrador, malware ou acesso físico ao disco pode acessar os arquivos. SQLCipher, desbloqueio por TPM, isolamento Bubblewrap e backups criptografados ainda precisam ser implementados e validados antes de serem considerados controles ativos.
