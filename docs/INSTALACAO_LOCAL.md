# Instalação e execução local

Estas instruções descrevem a versão atual do gerador Python/LaTeX. A interface web e o banco criptografado ainda não fazem parte desta etapa.

## 1. Requisitos

- Linux.
- Python 3.10 ou superior.
- LaTeX com pdflatex e os pacotes usados pelos modelos.
- Git.

Confira:

    python3 --version
    pdflatex --version

## 2. Obter o código

    git clone https://github.com/jphs682/Carteira.git
    cd Carteira

## 3. Preparar dados privados

O programa cria a pasta de dados padrão em ~/.local/share/carteira. Crie os diretórios e ajuste as permissões:

    install -d -m 700 "$HOME/.local/share/carteira/fotos"
    install -d -m 700 "$HOME/.local/share/carteira/gerados"
    install -d -m 700 "$HOME/.local/share/carteira/logs"

Coloque o arquivo associados.json em ~/.local/share/carteira/associados.json e as fotos em ~/.local/share/carteira/fotos/. O arquivo JSON deve ser uma lista de objetos com os campos esperados pelos templates. Consulte o README para o formato.

Copie os arquivos usando um canal local confiável. Não os envie ao GitHub, não os coloque dentro do clone e não os compartilhe em issues.

O timbre institucional é copiado do repositório para a pasta privada na primeira execução, se ainda não existir.

## 4. Executar

    python3 scripts/gerar.py

Os arquivos LaTeX são criados em ~/.local/share/carteira/gerados/. A compilação continua manual:

    cd "$HOME/.local/share/carteira/gerados"
    pdflatex -no-shell-escape main.tex

O PDF e os arquivos auxiliares permanecem nesse diretório privado. Restrinja também cópias, impressões e backups do PDF, pois ele contém dados pessoais.

## 5. Diretório alternativo

Para usar um diretório privado absoluto diferente:

    export CARTEIRA_DATA_DIR="/caminho/privado/carteira"
    install -d -m 700 "$CARTEIRA_DATA_DIR"
    python3 scripts/gerar.py

O caminho não pode ficar dentro do repositório. O usuário que executa o programa precisa ter permissão exclusiva sobre ele.

## 6. Verificação de permissões

    stat -c '%a %n' "$HOME/.local/share/carteira"
    find "$HOME/.local/share/carteira" -maxdepth 2 -type f -printf '%m %p\\n'

Diretórios devem ser privados (700) e arquivos de dados/saída (600). Faça essa verificação também após copiar fotos e o JSON.

## 7. Observações

- Não rode com sudo.
- Não habilite --shell-escape.
- Não coloque dados reais em data/ ou fotos/ do repositório.
- A proteção atual é por permissões do Linux. O JSON, fotos, TEX e PDF ainda não estão criptografados.
- Antes de usar dados reais em produção, conclua as etapas de SQLCipher, gerenciamento de chaves, isolamento do compilador e backup criptografado.
