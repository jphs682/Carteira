# Plano de testes — Carteira

**Estado:** plano para a aplicação Java/JavaFX; testes ainda não implementados.

## Estratégia
Testes unitários para domínio, integração para persistência/documentos e testes de sistema para fluxos JavaFX. Usar apenas dados e fotografias fictícios.

## Domínio e validação
- Dados válidos são aceitos.
- Campos obrigatórios ausentes geram mensagens claras.
- IDs duplicados são rejeitados.
- CPF inválido é sinalizado quando informado.
- Datas inválidas são rejeitadas.
- Dependente pertence ao associado correto.
- Foto ausente, inválida ou acima do limite é rejeitada.
- Caracteres especiais são tratados corretamente no LaTeX.

## Persistência e segurança
- Banco abre somente com chave correta.
- Chave incorreta impede acesso.
- Arquivo do banco não expõe dados em claro.
- Permissões restritivas são aplicadas.
- Logs não contêm dados pessoais ou segredos.
- Tentativas de autenticação são limitadas.
- Sessão bloqueia por inatividade e logout invalida acesso.
- Falhas transacionais não deixam gravação parcial.

## Importação
- JSON válido importa com contagem correta.
- JSON malformado gera relatório sem alterar origem.
- Duplicidades e fotos ausentes são identificadas.
- Campos desconhecidos são reportados.
- Cancelamento não grava dados.
- Falha reverte transação.
- Contagens e amostras são conferidas após importação.

## Geração
- Emissão individual produz PDF válido.
- Lote apresenta resultado por associado.
- Falha em um item é reportada.
- Acentos e caracteres especiais aparecem corretamente.
- Fotos correspondem aos titulares.
- Datas/anos configurados aparecem corretamente.
- Processo não usa shell escape nem acessa rede/banco.
- Temporários são removidos em sucesso e falha.

## Backup
- Backup criptografado e integridade verificada.
- Restauração recupera dados e arquivos.
- Chave incorreta impede restauração.
- Restauração não sobrescreve a base atual sem confirmação e cópia de segurança.
- Procedimento testado em ambiente separado.

## Interface
- Login, logout e bloqueio por inatividade.
- Cadastro, edição, pesquisa e filtros.
- Validação direciona para o campo a corrigir.
- Substituição de foto exige confirmação.
- Lote pode ser conferido antes da emissão.
- Cancelamento não altera dados indevidamente.
- Navegação básica por teclado funciona.

## Critério de conclusão
Casos críticos de segurança, importação, emissão, backup e restauração devem passar antes do uso com dados reais. Falhas críticas bloqueiam a publicação.
