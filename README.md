# Carteira — geração local de carteirinhas

Aplicação local para preparar e gerar carteirinhas de associados. O projeto está migrando do gerador legado Python/JSON/LaTeX para uma aplicação desktop Java + JavaFX.

> **Escopo:** geração de carteirinhas. Não é um sistema administrativo geral da associação.

## Situação do projeto

- **Legado:** gerador Python, dados JSON de entrada e modelos LaTeX.
- **Nova aplicação:** fundação JavaFX inicial criada; ainda não realiza cadastro, persistência ou geração de PDF.
- **Interface:** desktop JavaFX.
- **Linguagem/build:** Java 25 e Maven.
- **Domínio:** modelos iniciais de associado, dependente, endereço e emissão. Contrato de repositório e serviço inicial de associados.
- **Testes:** JUnit 5, com testes iniciais do domínio.
- **Persistência:** ainda não implementada. Banco local criptografado depende de prova de conceito de driver/licença.
- **Segurança:** requisitos documentados; autenticação, banco criptografado, gestão de chaves e backup protegido ainda não estão implementados.

## Executar a aplicação

Requisitos: JDK 25 e Maven 3.9 ou superior.

Verificar ambiente:

```bash
java -version
mvn -version
```

Executar testes:

```bash
mvn clean test
```

Abrir a aplicação JavaFX:

```bash
mvn javafx:run
```

Gerar os artefatos de compilação:

```bash
mvn clean package
```

## Estrutura inicial

```text
src/
├── main/
│   ├── java/br/com/carteira/
│   │   ├── app/
│   │   ├── controller/
│   │   └── model/
│   └── resources/views/
└── test/java/br/com/carteira/model/
```

## Documentação

- [Requisitos](docs/REQUISITOS.md)
- [Arquitetura-alvo](docs/ARQUITETURA.md)
- [Modelo de dados](docs/MODELO_DE_DADOS.md)
- [Segurança](docs/SEGURANCA.md)
- [Plano de migração](docs/PLANO_MIGRACAO.md)
- [Plano de testes](docs/TESTES.md)

## Legado

O código Python e os templates LaTeX permanecem como referência até a nova aplicação reproduzir corretamente os documentos e passar pelos testes de migração. Consulte [instalação do legado](docs/INSTALACAO_LOCAL.md), [modelo de ameaças](docs/MODELO_DE_AMEACAS.md) e [política de segurança](SECURITY.md).

## Privacidade

O repositório é público. Nunca versionar dados reais de associados, fotografias, PDFs, bancos, backups, senhas ou chaves. Use somente dados fictícios nos testes. Armazenamento em diretório privado e permissões POSIX não equivalem a criptografia.

## Próximos passos

Validar build e execução no ambiente de desenvolvimento, refinar os modelos a partir do legado e então avançar para prova de conceito de persistência criptografada e autenticação. A fundação atual não deve ser usada para armazenar dados reais.
