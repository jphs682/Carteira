# Arquitetura do Carteira

**Estado:** arquitetura-alvo planejada para a migração. Não representa funcionalidades já implementadas.

## 1. Contexto

Carteira é uma aplicação desktop local para cadastro mínimo de associados e geração de carteirinhas. O projeto atual utiliza Python, JSON e templates LaTeX. A evolução definida é Java + JavaFX, mantendo o escopo exclusivo de emissão.

## 2. Decisões

| Tema | Decisão | Estado |
|---|---|---|
| Aplicação | Desktop local | Definido |
| Interface | JavaFX | Definido |
| Linguagem | Java 25 LTS | Linha-base proposta |
| JavaFX | JavaFX 25 LTS | Linha-base proposta |
| Build | Maven | Definido |
| Persistência | Banco local criptografado | Driver pendente de prova de conceito |
| Documentos | Preservar LaTeX inicialmente | Definido |
| Plataforma inicial | Linux | Definido |
| Escopo | Gerador de carteirinhas | Definido |
| Segurança | Forte, com criptografia e gestão de chaves | Requisito |

As versões e compatibilidade deverão ser confirmadas na configuração real do Maven. A escolha do driver JDBC depende de compatibilidade, licenciamento, distribuição e recuperação.

## 3. Arquitetura lógica

```text
Interface JavaFX
      |
      v
Serviços / casos de uso / validação
      |                         |
      v                         v
Repositórios + banco       LaTeX + PDF
      |                         |
      +------------+------------+
                   v
       Segurança e infraestrutura
       Chaves | Fotos | Logs | Backup
```

## 4. Organização proposta

```text
src/main/java/br/com/carteira/
├── app/
├── controller/
├── model/
├── service/
├── repository/
├── security/
├── document/
└── infrastructure/
src/main/resources/
├── views/
├── css/
├── images/
└── templates/
src/test/java/
docs/
legacy/
```

## 5. Responsabilidades

- **Interface JavaFX:** exibir dados e encaminhar ações; sem SQL ou regras complexas.
- **Serviços:** coordenar cadastro, validação, importação, emissão e backup.
- **Domínio:** representar associado, dependente, endereço e emissão, protegendo invariantes.
- **Repositórios:** abstrair leitura e gravação.
- **Documentos:** preparar arquivos temporários, invocar LaTeX e validar PDFs.
- **Segurança/infraestrutura:** gerenciar caminhos, chaves, autenticação, permissões, logs e backups.

## 6. Geração de documentos

Os templates `frente.tex`, `pagamento.tex` e `main.tex` serão mantidos inicialmente. Os dados serão fornecidos por arquivos temporários em diretório privado.

O processo LaTeX deverá executar sem shell escape, em diretório temporário exclusivo, sem acesso ao banco, às chaves ou à rede, com limites de tempo/recursos e limpeza mesmo em caso de falha. A ferramenta de compilação será confirmada em teste de reprodução dos modelos.

## 7. Persistência e criptografia

A aplicação exige criptografia real do banco em repouso. Senha de login e permissões de arquivo, isoladamente, não satisfazem o requisito.

A solução JDBC será escolhida após prova de conceito que valide criptografia integral, compatibilidade Java/Linux, licença, manutenção, empacotamento, backup e recuperação. Não assumir que o driver SQLite JDBC comum criptografa o banco automaticamente.

## 8. Migração do legado

- `scripts/gerar.py`: substituir gradualmente por serviços Java.
- `associados.json`: importar por fluxo assistido, preservando o original.
- `fotos/`: migrar para armazenamento privado protegido.
- `templates/*.tex`: preservar e parametrizar.
- Logs e arquivos gerados: manter fora do Git.
- `legacy/`: referência histórica sem dados pessoais, se necessário.

## 9. Princípios

Separação de responsabilidades; encapsulamento e composição antes de herança artificial; menor privilégio; segurança por padrão; falha segura; logs sem dados pessoais; importação não destrutiva; testes automatizados.
