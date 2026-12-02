# Arquitetura e decisões técnicas

**Estado:** fundação local em implementação. Este documento separa o que já existe do que ainda é plano.

## Objetivo e escopo

O Carteira é uma ferramenta local para preparar e gerar carteirinhas de associados a partir de dados e fotos, usando modelos LaTeX. Não administra associados, finanças, assembleias, pagamentos ou outras rotinas da associação.

## Componentes atuais

- Python: leitura e validação do arquivo de dados e renderização dos modelos.
- JSON: formato de entrada legado para os registros.
- Templates LaTeX: frente, verso/pagamento e documento principal.
- pdflatex: compilação manual do arquivo principal.
- Diretório privado local: fotos, JSON, logs e arquivos gerados.

## Fluxo atual

    JSON local + fotos
            |
            v
    scripts/gerar.py ---- templates/*.tex
            |
            v
    arquivos .tex privados
            |
            v
    pdflatex (execução manual)
            |
            v
    PDF privado para impressão

## Separação entre código e dados

O clone do Git deve conter código, templates e documentação. Dados de associados e artefatos de geração ficam fora do repositório, por padrão em:

    ~/.local/share/carteira/
    ├── associados.json
    ├── fotos/
    ├── gerados/
    └── logs/
        └── sistema.log

É possível definir outro caminho absoluto por CARTEIRA_DATA_DIR. Não use uma pasta sincronizada/publicada nem uma pasta dentro do clone do repositório.

Permissões padrão pretendidas: diretórios 0700, arquivos gerados e log 0600. Isso é controle de acesso local, não criptografia.

## Decisões e estado

| Decisão | Estado |
|---|---|
| Aplicação executada localmente | Decidido |
| Não publicar dados e artefatos | Implementado em .gitignore e script |
| Dados fora do repositório | Implementado como padrão no script |
| Permissões privadas POSIX | Implementado no armazenamento atual |
| Interface web Flask | Planejada, não implementada |
| Banco SQLCipher | Planejado, não implementado |
| Desbloqueio por TPM/systemd-creds | Pendente de inventário do computador |
| Senha + Argon2id | Alternativa a projetar e testar |
| Worker LaTeX isolado por Bubblewrap | Planejado |
| Backup criptografado e restauração testada | Planejado |

## Evolução proposta

1. Confirmar distribuição Linux, systemd e disponibilidade de TPM.
2. Formalizar o modelo de dados e migrar JSON para banco criptografado com procedimento de backup e verificação.
3. Implementar interface local com autenticação, proteção CSRF, sessões curtas e bind em loopback.
4. Isolar a compilação LaTeX sem rede, sem acesso ao banco e com limites de recursos.
5. Implantar backup criptografado, chave de recuperação independente e teste de restauração.
6. Criar testes automatizados para validação, geração, permissões e caminhos.

Não anunciar qualquer camada planejada como proteção já ativa.
