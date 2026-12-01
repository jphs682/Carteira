<!-- markdownlint-disable MD025 -->

# Sistema de Geração de Carteirinhas em LaTeX

Sistema em Python para gerar carteirinhas automaticamente usando:

- JSON
- Templates LaTeX
- Geração automática de arquivos `.tex`
- Compilação PDF com `pdflatex`

---

## 📁 Estrutura do Projeto

```text
projeto/
├── data/
│   └── associados.json
│
├── fotos/
│   ├── 108.jpg
│   ├── 109.jpg
│   └── Timbre.png
│
├── gerados/
│   ├── frente_108.tex
│   ├── pagamento_108.tex
│   └── main.tex
│
├── logs/
│   └── sistema.log
│
├── scripts/
│   └── gerar.py
│
├── templates/
│   ├── frente.tex
│   ├── pagamento.tex
│   └── main.tex
│
└── pdf/--

```

# Como o Sistema Funciona

O fluxo é:

```text id="6k1vqa"
JSON -> Python -> Templates LaTeX -> Arquivos TEX -> PDF
```

## Funcionamento do Script

O script:

- Lê o JSON
- Carrega os templates
- Substitui variáveis
- Gera arquivos `.tex`
- Monta o `main.tex`
- Compila o PDF

---

## Instalação

### Python

Necessário:

```text id="3a8kqp"
Python 3.10+
```

Verificar:

```bash id="7m2vwe"
python3 --version
```

---

## Instalar LaTeX (Omarchy / Arch Linux)

### Instalação recomendada

```bash id="9p1xsa"
sudo pacman -Sy
sudo pacman -S texlive-bin texlive-core texlive-latexextra texlive-latexrecommended
```

---

### Verificar instalação

```bash id="5t8cnd"
pdflatex --version
```

Se aparecer a versão, está instalado corretamente.

# Estrutura do JSON

Arquivo:

data/associados.json

O sistema lê uma lista de associados em formato JSON.

Exemplo:

```json
[
  {
    "id": "000",
    "nome": "Nome do associado",
    "nascimento": "00/00/0000",
    "cpf": "000.000.000-00",
    "rg": "0.00000",
    "estado_civil": "estado_civil ",
    "profissao": "profissao",
    "endereco": "endereco",
    "filiado": "00/00/0000",
    "foto": "000.jpg",
    "filhos": [
      "Nome dos Filhos",
      "Fulano de Tal"
    ],
    "conjuge": "Nome da esposa ou marido"
  }
]
```

Observações:

- O arquivo deve conter uma lista (`[]`) de associados.
- Cada associado deve estar separado por vírgula.
- O JSON deve ser válido.
- O campo `foto` deve corresponder a um arquivo existente na pasta `fotos/`.
``

---

## Fotos

As fotos ficam em:

```text id="2v9rse"
fotos/
```

O nome da foto deve bater com o json:

```text id="8c3ypl"
foto
108.jpg
```

---

## Templates

Os templates ficam em:

```text id="1n6kqd"
templates/
```

### Arquivos

- `frente.tex`
- `pagamento.tex`
- `main.tex`

---

## Variáveis Disponíveis

## Variáveis dos Templates

### No template

```text id="7z2lcp"
{{nome}}
{{cpf}}
{{rg}}
{{foto}}
```

Essas variáveis são substituídas pelo Python.

---

## Importante

O sistema NÃO usa mais `Jinja2`.

A substituição é feita usando:

```python id="5h1nrd"
.replace()
```

Isso evita problemas de parsing com LaTeX.

---

## `main.tex`

O `main.tex` deve conter:

```tex id="1m8vty"
% CONTEUDO_GERADO
```

Exemplo:

```tex id="6q4xke"
\documentclass[a4paper,landscape]{article}

\usepackage[utf8]{inputenc}
\usepackage{graphicx}
\usepackage[margin=1cm]{geometry}
\usepackage{xcolor}
\usepackage{array}

\pagestyle{empty}

\begin{document}

% CONTEUDO_GERADO

\end{document}
```

## Como Executar

### Gerar arquivos TEX

Na raiz do projeto:

```bash id="4f7mqa"
python3 scripts/gerar.py
```

---

## O que será gerado

```text id="1v8cpr"
gerados/
├── frente_108.tex
├── pagamento_108.tex
└── main.tex
```

---

## Gerar PDF

Entrar na pasta:

```bash id="8j3tne"
cd gerados
```

Compilar:

```bash id="2w6kld"
pdflatex main.tex
```

## Resultado

Serão criados:

- `main.pdf`
- Logs do sistema

---

## Logs

Os logs ficam em:

```text id="7l2mqp"
logs/sistema.log
```

Ver logs em tempo real:

```bash id="9k4sdt"
tail -f logs/sistema.log
```

---

## Erros Comuns

### `pdflatex` não encontrado

Erro:

```text id="3n7xua"
command not found: pdflatex
```

Solução:

```bash id="1c8vwe"
sudo pacman -S texlive-bin texlive-core
```

---

### Erro de imagem

Erro:

```text id="0f5yrl"
File not found
```

## Verificar Imagens

Antes da compilação, verificar:

- Nome da imagem
- Caminho do arquivo
- Extensão correta

---

## Problemas Comuns

### JSON inválido

Erro comum:

Falta de vírgula entre objetos.

Exemplo incorreto:

```json
[
  {
    "id": "108"
  }
  {
    "id": "109"
  }
]
```

Exemplo correto:

```json
[
  {
    "id": "108"
  },
  {
    "id": "109"
  }
]
```

Validar o arquivo antes de executar:

```bash
python3 -m json.tool data/associados.json
```

Se não houver mensagens de erro, o JSON está válido.
 Encoding UTF-8

---

## Estrutura Correta dos Inputs

Dentro do `main.tex` gerado:

```tex id="2cx9r7"
\input{frente_108}
\input{pagamento_108}
```

NÃO usar:

```tex id="3l0p8w"
\input{gerados/frente_108}
```

pois o `main.tex` já está dentro da pasta `gerados/`.

---

## Melhorias Futuras

### Gerar PDF automaticamente

Adicionar no Python:

```python id="8f1dka"
import subprocess

subprocess.run(
    ["pdflatex", "main.tex"],
    cwd="gerados"
)
```

## Limpeza Automática

Arquivos auxiliares:

- `.aux`
- `.log`
- `.out`

Podem ser removidos após a compilação.

---

## Pipeline Completa

Fluxo final:

```text
JSON
 ↓
Python
 ↓
Templates TEX
 ↓
Arquivos TEX
 ↓
main.tex
 ↓
pdflatex
 ↓
PDF final
```

---

## Autor

Projeto interno de geração automática de carteirinhas.
