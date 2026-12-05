# Plano de migração — Carteira para Java/JavaFX

**Versão:** 1.1  
**Estado:** Etapa 2 iniciada; fundação inicial versionada em branch própria.

## Resultado esperado
Aplicação desktop local JavaFX para cadastro mínimo e geração de carteirinhas, mantendo o escopo restrito e elevando a proteção dos dados.

## Estratégia
Migração gradual. O legado continua preservado para consulta. Dados originais não serão apagados nem sobrescritos durante importação. A nova aplicação só substitui o legado após critérios de aceite comprovados.

## Etapas

### 1. Planejamento e documentação
- [x] Escopo: somente geração de carteirinhas.
- [x] Interface desktop JavaFX.
- [x] Requisitos, arquitetura, modelo de dados e segurança documentados.
- [x] Plano de migração e testes documentados.
- [ ] Revisão das pendências com responsáveis pelo uso.
**Saída:** decisões registradas e pendências explícitas.

### 2. Fundação Java/POO — em andamento
- [x] Projeto Maven com Java 25 e dependências JavaFX.
- [x] Estrutura inicial de pacotes e recursos FXML.
- [x] Modelos iniciais Associado, Dependente, Endereco e Carteirinha.
- [x] Inicialização JavaFX e tela principal provisória.
- [x] JUnit 5 e testes iniciais de domínio.
- [x] Workflow GitHub Actions para executar Maven verify com JDK 25.
- [ ] Validar build e execução em ambiente com JDK 25/Maven.
- [ ] Refinar os modelos após conferir integralmente os dados legados.
- [ ] Definir interfaces de repositório e serviços sem acoplar a tecnologia de banco.
**Saída:** aplicação inicia e testes de domínio passam em ambiente validado.

### 3. Persistência e segurança
- Fazer prova de conceito do banco criptografado e driver JDBC.
- Avaliar licença, compatibilidade, distribuição e recuperação.
- Implementar autenticação Argon2id e gestão de chaves.
- Implementar repositórios, fotos protegidas e backups.
- Testar permissões, criptografia e restauração.
**Saída:** persistência local segura demonstrável.

### 4. Interface desktop
- Login e bloqueio por inatividade.
- Tela principal.
- Cadastro, edição, consulta e pesquisa.
- Dependentes e fotos.
- Validações e acessibilidade básica.
**Saída:** manutenção de dados funcional.

### 5. Importação e geração
- Importador JSON com relatório de inconsistências.
- Parametrização dos templates LaTeX.
- Execução isolada do compilador.
- Emissão individual e em lote.
- Prévia, exportação e histórico.
- Comparação dos PDFs com os modelos aprovados.
**Saída:** emissão funcional validada.

### 6. Testes e transição
- Testes funcionais, integração, segurança e recuperação.
- Empacotamento Linux.
- Documentação de instalação, atualização e backup.
- Piloto com dados fictícios.
- Migração controlada, conferência de contagens e amostras.
- Preservação do legado até aprovação.
**Saída:** versão apta a uso controlado.

## Importação legada
1. Selecionar JSON e pasta de fotos.
2. Ler sem alterar origem.
3. Validar estrutura, campos, duplicidades e imagens.
4. Exibir relatório de válidos, inválidos e ambíguos.
5. Permitir correção ou cancelamento.
6. Importar em transação.
7. Conferir contagens e amostras.
8. Fazer backup antes da migração definitiva.
9. Preservar origem até validação final.

Nenhum dado pode ser descartado silenciosamente.

## Riscos
| Risco | Mitigação |
|---|---|
| Driver criptográfico incompatível/caro | Prova de conceito antes da decisão |
| PDF visualmente diferente | Comparação e aprovação dos modelos |
| JSON inconsistente | Importação assistida |
| Perda de chave | Recuperação independente e testes |
| Falha LaTeX | Isolamento, limites e limpeza |
| Crescimento de escopo | Manter gestão geral fora do projeto |
| Dados no Git | .gitignore, revisão e dados fictícios |

## Condição para avançar
Validar compilação e execução da fundação JavaFX e revisar os modelos de domínio. A escolha do banco/driver criptografado exige evidência técnica e de licenciamento.
