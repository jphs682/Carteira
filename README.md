# Carteira — geração local de carteirinhas

Aplicação em evolução para preparar e gerar carteirinhas de associados usando Python e modelos LaTeX.

> **Escopo:** gerar carteirinhas. Este projeto não é um sistema administrativo da associação.

## Situação atual

O repositório contém o gerador Python legado e os templates LaTeX. A fundação de segurança local está sendo aplicada: os dados, fotos, logs e arquivos gerados ficam fora do clone do Git, em diretório privado do usuário.

A interface web local, autenticação, banco SQLCipher, integração TPM, isolamento Bubblewrap e backup criptografado ainda não estão implementados. Consulte a documentação para distinguir controles ativos de etapas planejadas.

## Arquitetura atual

```text
JSON privado + fotos privadas
          |
          v
scripts/gerar.py + templates LaTeX
          |
          v
arquivos .tex privados
          |
          v
pdflatex (manual, sem shell escape)
          |
          v
PDF privado para impressão
```

## Requisitos

- Linux
- Python 3.10+
- LaTeX com `pdflatex` e pacotes exigidos pelos templates
- Git

## Instalação

Clone o projeto:

```bash
git clone https://github.com/jphs682/Carteira.git
cd Carteira
```

Crie os diretórios privados:

```bash
install -d -m 700 "$HOME/.local/share/carteira/fotos"
install -d -m 700 "$HOME/.local/share/carteira/gerados"
install -d -m 700 "$HOME/.local/share/carteira/logs"
```

Coloque o arquivo `associados.json` em `~/.local/share/carteira/associados.json` e as fotos em `~/.local/share/carteira/fotos/`. Não use dados reais dentro do repositório.

Execute:

```bash
python3 scripts/gerar.py
```

Compile manualmente:

```bash
cd "$HOME/.local/share/carteira/gerados"
pdflatex -no-shell-escape main.tex
```

Consulte [docs/INSTALACAO_LOCAL.md](docs/INSTALACAO_LOCAL.md) para instruções completas.

## Estrutura de dados JSON

O arquivo deve conter uma lista de objetos:

```json
[
  {
    "id": "000",
    "nome": "Nome de exemplo",
    "nascimento": "00/00/0000",
    "cpf": "000.000.000-00",
    "rg": "0000000",
    "estado_civil": "Solteiro",
    "profissao": "Profissão",
    "endereco": "Endereço",
    "filiado": "00/00/0000",
    "foto": "000.jpg",
    "filhos": [],
    "conjuge": ""
  }
]
```

Use apenas dados fictícios nos testes. IDs devem ser únicos e compostos por letras, números, hífen ou sublinhado. O nome da foto deve ser apenas o nome do arquivo, sem diretórios.

## Dados e privacidade

O repositório é público. Nunca envie para o GitHub dados pessoais, fotos de associados, PDFs, arquivos gerados, bancos, backups, senhas ou chaves.

O local padrão de armazenamento é:

```text
~/.local/share/carteira/
├── associados.json
├── fotos/
├── gerados/
└── logs/
```

O diretório pode ser alterado com a variável `CARTEIRA_DATA_DIR`, que deve conter um caminho absoluto fora do clone do repositório.

A proteção implementada nesta etapa usa permissões POSIX (diretórios 0700 e arquivos gerados/log 0600). **Isso não é criptografia.** Para o estado das proteções e riscos conhecidos, leia [SECURITY.md](SECURITY.md) e [docs/MODELO_DE_AMEACAS.md](docs/MODELO_DE_AMEACAS.md).

## Documentação

- [Arquitetura e decisões](docs/ARQUITETURA.md)
- [Instalação local](docs/INSTALACAO_LOCAL.md)
- [Modelo de ameaças](docs/MODELO_DE_AMEACAS.md)
- [Checklist de testes de segurança](docs/TESTES_SEGURANCA.md)
- [Política de segurança](SECURITY.md)

## Limitações conhecidas

- O gerador ainda é um script Python, não uma aplicação web.
- A compilação PDF ainda é manual.
- Os dados JSON, fotos, TEX e PDFs ainda não são criptografados pela aplicação.
- O template de pagamentos contém anos fixos; a parametrização será tratada em uma etapa posterior.
- O exemplo legado `data/associados.old.json` não é uma base de produção.

## Licença

MIT.
