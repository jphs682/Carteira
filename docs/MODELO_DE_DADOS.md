# Modelo de dados — Carteira

**Estado:** modelo conceitual inicial; confirmar campos com JSON e templates antes da implementação.

## Entidades
- **Associado:** identificador interno, nome, CPF (quando necessário), RG, nascimento, estado civil, profissão, filiação e referências a endereço/fotografia. Coletar somente dados necessários à emissão.
- **Endereco:** identificador, logradouro, número, complemento, bairro, município, UF e CEP. A decomposição será confirmada conforme os dados legados.
- **Dependente:** identificador, associado titular, nome, parentesco e nascimento quando necessário.
- **Fotografia:** identificador, associado, referência opaca de armazenamento, formato validado, tamanho, hash de integridade e data de atualização. Não aceitar caminhos arbitrários fornecidos pelo usuário.
- **EmissaoCarteirinha:** identificador, associado, data/hora, status, referência privada ao arquivo e mensagem técnica sanitizada. Guardar somente o necessário para histórico operacional.
- **UsuarioLocal:** identificador, nome de exibição, login, hash Argon2id com parâmetros, situação e data de criação. Senhas e chaves nunca são armazenadas em texto puro.

## Relacionamentos
- Associado 1:N Dependente.
- Associado 1:N EmissaoCarteirinha.
- Associado 1:N Fotografia ao longo do tempo (ou 1:1 para fotografia vigente).
- Associado 0..1:1 Endereco, sujeito à confirmação.
- UsuarioLocal administra a aplicação.

## Integridade
- IDs únicos; chaves estrangeiras ativas.
- CPF não será chave primária.
- Datas armazenadas em formato consistente.
- Exclusão deve considerar retenção do histórico; avaliar inativação.
- Caminhos absolutos não serão aceitos diretamente do formulário.
- Importação deve identificar duplicidades e inconsistências antes de gravar.

## Mapeamento inicial do JSON legado
| Campo JSON | Destino conceitual |
|---|---|
| id, nome, nascimento, cpf, rg | Associado |
| estado_civil, profissao | Associado |
| endereco | Endereco (decomposição a confirmar) |
| filiado | Significado a confirmar |
| foto | Fotografia |
| filhos | Dependente |
| conjuge | Campo/regra a confirmar |

A importação definitiva depende de validar significados e casos anonimizados.
