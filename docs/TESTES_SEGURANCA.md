# Checklist de testes de segurança

Execute em ambiente de teste, com dados fictícios. Não use os dados reais dos associados.

## Repositório

- [ ] git status --short não mostra dados pessoais, fotos reais, PDFs, arquivos .tex, bancos ou chaves.
- [ ] git check-ignore -v confirma as regras para arquivos privados.
- [ ] Nenhum segredo ou dado pessoal aparece no histórico Git.

## Armazenamento local

- [ ] Diretórios privados estão com modo 700.
- [ ] JSON, logs e arquivos gerados estão com modo 600.
- [ ] A pasta de dados está fora do clone.
- [ ] O processo não é executado como root.

## Validação

- [ ] JSON inválido é rejeitado com erro compreensível.
- [ ] IDs inválidos e duplicados não geram arquivos.
- [ ] Foto ausente, extensão inesperada e nome com caminho são rejeitados.
- [ ] Link simbólico como foto é rejeitado.
- [ ] Texto com caracteres especiais LaTeX é escapado.
- [ ] Valores vazios de filhos e cônjuge não quebram o template.

## Compilação

- [ ] Compilação manual usa pdflatex -no-shell-escape.
- [ ] Arquivos temporários e PDF ficam na área privada.
- [ ] O PDF gerado foi inspecionado visualmente com dados fictícios.

## Ainda não implementado

- [ ] Banco SQLCipher: banco não abre sem chave ou com chave errada.
- [ ] Gestão de chave: segredo não aparece em argumentos, ambiente ou logs.
- [ ] Web local: servidor escuta somente em 127.0.0.1.
- [ ] Autenticação, CSRF, sessão e bloqueio por inatividade.
- [ ] Worker LaTeX isolado sem rede e sem acesso a dados não necessários.
- [ ] Backup criptografado com chave de recuperação independente.
- [ ] Restauração integral do backup validada.


A automação em `.github/workflows/tests.yml` executa os testes unitários em pushes para `main` e `security/**`, em pull requests e por acionamento manual.
