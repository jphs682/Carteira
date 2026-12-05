# Requisitos do Carteira

**Versão:** 1.0  
**Etapa:** planejamento da migração para Java/JavaFX  
**Status:** documento de referência; os requisitos ainda não estão implementados na nova aplicação.

## 1. Visão do produto

O Carteira será uma aplicação desktop para Linux, desenvolvida em Java e JavaFX, destinada à preparação e geração de carteirinhas de associados de uma entidade. O sistema deverá permitir manter os dados necessários à emissão, organizar fotografias e produzir documentos PDF a partir dos modelos existentes.

O projeto não pretende se tornar um sistema completo de gestão associativa.

## 2. Objetivos

- Substituir gradualmente o gerador procedural em Python por uma aplicação Java orientada a objetos.
- Oferecer interface gráfica desktop simples e acessível.
- Preservar o formato visual e as regras válidas dos modelos LaTeX existentes.
- Proteger dados pessoais, fotografias, documentos gerados e cópias de segurança.
- Permitir emissão individual e em lote, com conferência antes da geração.
- Importar os registros legados sem perda silenciosa de informações.

## 3. Escopo funcional

### 3.1 Incluído

1. Autenticação local de usuários autorizados.
2. Cadastro e edição dos dados necessários à carteirinha.
3. Consulta, pesquisa, ordenação e filtragem de associados.
4. Cadastro e gerenciamento de dependentes, quando aplicável ao modelo da carteirinha.
5. Inclusão, substituição e validação de fotografias.
6. Validação de campos obrigatórios, formatos e identificadores duplicados.
7. Geração individual e em lote.
8. Prévia ou conferência dos dados antes da emissão.
9. Exportação de PDF para impressão.
10. Histórico mínimo de emissões (associado, data, resultado e arquivo/referência), sem duplicar dados pessoais desnecessariamente.
11. Importação assistida do JSON legado.
12. Backup e restauração protegidos.
13. Configurações locais e encerramento seguro da sessão.

### 3.2 Fora do escopo

- Controle financeiro, mensalidades ou contabilidade.
- Gestão de reuniões, assembleias, eleições ou eventos.
- Gestão de funcionários ou patrimônio.
- Portal público, aplicativo móvel ou serviço multiusuário em rede.
- Emissão de documentos oficiais de terceiros.
- Funcionalidades gerais de administração da associação.

## 4. Requisitos não funcionais

- **Plataforma inicial:** Linux desktop.
- **Interface:** JavaFX, com navegação por teclado e mensagens de validação claras.
- **Linguagem:** Java 25 LTS como linha-base proposta.
- **Interface gráfica:** JavaFX 25 LTS como linha-base proposta.
- **Build e dependências:** Maven.
- **Persistência:** banco local com criptografia integral em repouso; a tecnologia/driver só será escolhida após prova de conceito de compatibilidade, licença e distribuição.
- **Privacidade:** dados reais nunca devem ser armazenados no repositório Git.
- **Segurança:** autenticação, derivação segura de senha, gestão independente de chaves, armazenamento privado, backups protegidos e logs sem dados pessoais.
- **Resiliência:** falhas na geração não podem corromper os registros.
- **Manutenibilidade:** separação entre interface, regras de negócio, persistência e geração de documentos.
- **Testabilidade:** regras críticas devem ser testáveis sem abrir a interface gráfica.

## 5. Regras de negócio iniciais

- Cada associado deve possuir identificador interno único.
- CPF, quando informado, deve ser validado e não pode gerar duplicidade indevida.
- A fotografia deve ser validada quanto à existência, formato e tamanho permitido.
- O sistema deve informar registros incompletos antes de permitir a emissão.
- Uma emissão em lote deve apresentar resumo dos registros selecionados e permitir cancelar antes de iniciar.
- A falha na emissão de um associado deve ser registrada e não pode impedir silenciosamente a emissão dos demais.
- A aplicação deve preservar os dados originais durante importações e migrações.
- Os anos e períodos exibidos nos modelos não devem permanecer fixos no código/template quando puderem ser configurados.

As regras definitivas de campos, obrigatoriedade e layout serão confirmadas comparando os templates e exemplos existentes com a entidade responsável.

## 6. Requisitos de segurança

- Senhas armazenadas somente como hash resistente a ataques offline, preferencialmente Argon2id com parâmetros calibrados.
- Banco de dados criptografado em repouso.
- Chave mestra independente da senha de login.
- Fotos, PDFs temporários e backups protegidos por controles equivalentes ao banco.
- Diretórios e arquivos com permissões restritivas.
- LaTeX executado sem shell escape, em diretório temporário isolado, sem acesso ao banco ou à rede e com limites de recursos.
- Logs sem CPF, endereço, fotografia, senha, chave ou conteúdo integral de cadastro.
- Procedimento documentado de recuperação de chave e restauração.
- Nenhum controle planejado poderá ser anunciado como implementado antes de testes verificáveis.

## 7. Critérios de aceite

A migração funcional será considerada apta quando:

- for possível autenticar e encerrar a sessão;
- cadastrar, editar, localizar e consultar associados;
- validar e armazenar fotografias de forma protegida;
- importar dados legados e apresentar inconsistências sem descartar registros;
- gerar uma carteirinha individual e um lote;
- produzir PDFs visualmente conferidos com os modelos aprovados;
- registrar o resultado das emissões;
- criar backup e restaurá-lo em ambiente de teste;
- comprovar criptografia do armazenamento e proteção das chaves;
- os testes automatizados essenciais passarem;
- não houver dados pessoais ou segredos versionados.

## 8. Premissas e pendências

- A primeira plataforma-alvo é Linux.
- O uso será local, em computador autorizado.
- O layout atual em LaTeX será preservado inicialmente.
- A escolha final do driver de banco criptografado depende de prova de conceito, custo/licença e empacotamento.
- Formatos, dimensões, limites de imagem e campos definitivos deverão ser confirmados antes da implementação.
- A política de usuários (conta única ou múltiplas contas locais) será fechada no desenho detalhado de autenticação.
