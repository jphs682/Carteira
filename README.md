# Carteira — geração local de carteirinhas

Aplicação local para preparar e gerar carteirinhas de associados. O projeto está em fase de migração planejada do gerador legado Python/JSON/LaTeX para uma aplicação desktop Java + JavaFX.

> **Escopo:** geração de carteirinhas. Não é um sistema administrativo geral da associação.

## Situação do projeto

- **Legado existente:** gerador Python, dados JSON de entrada e modelos LaTeX.
- **Nova aplicação:** planejada; a implementação Java/JavaFX ainda não começou.
- **Interface escolhida:** desktop JavaFX.
- **Persistência-alvo:** banco local com criptografia integral; driver e licenciamento dependem de prova de conceito.
- **Segurança:** requisitos documentados; autenticação Java, banco criptografado, gestão de chaves e backup protegido ainda não estão implementados.

## Documentação da migração

- [Requisitos funcionais e não funcionais](docs/REQUISITOS.md)
- [Arquitetura-alvo](docs/ARQUITETURA.md)
- [Modelo conceitual de dados](docs/MODELO_DE_DADOS.md)
- [Arquitetura de segurança](docs/SEGURANCA.md)
- [Plano de migração](docs/PLANO_MIGRACAO.md)
- [Plano de testes](docs/TESTES.md)

## Legado

O código Python e os templates LaTeX permanecem como referência até a nova aplicação reproduzir corretamente os documentos e passar pelos testes de migração. Consulte também:

- [Instalação do legado](docs/INSTALACAO_LOCAL.md)
- [Modelo de ameaças legado](docs/MODELO_DE_AMEACAS.md)
- [Política de segurança](SECURITY.md)

## Privacidade

O repositório é público. Nunca versionar dados reais de associados, fotografias, PDFs, bancos, backups, senhas ou chaves. Use somente dados fictícios nos testes. Armazenamento em diretório privado e permissões POSIX não equivalem a criptografia.

## Próxima etapa

Após revisar e aprovar o planejamento, a próxima fase será criar a fundação Maven/JavaFX, os modelos de domínio e os testes iniciais, sem importar dados reais.
