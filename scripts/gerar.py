"""
Sistema de geração de carteirinhas de associados.

Descrição:
    Gera arquivos LaTeX para impressão de carteirinhas de associados
    a partir de dados armazenados em um arquivo JSON.

Fluxo:
    1. Carrega os associados do JSON.
    2. Carrega os templates LaTeX.
    3. Renderiza os dados dos associados.
    4. Gera arquivos .tex individuais.
    5. Monta o arquivo main.tex final.
    6. Emite relatório de execução.

Entradas:
    - data/associados.json
    - templates/frente.tex
    - templates/pagamento.tex
    - templates/main.tex
    - fotos/

Saídas:
    - gerados/frente_*.tex
    - gerados/pagamento_*.tex
    - gerados/main.tex
    - logs/sistema.log
"""

import logging
import json
import os
import re
import shutil
import time
from pathlib import Path

from logging.handlers import RotatingFileHandler

# Código e templates permanecem no repositório; dados pessoais nunca.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XDG_DATA_HOME = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
DATA_DIR_CONFIGURADA = Path(
    os.environ.get("CARTEIRA_DATA_DIR", XDG_DATA_HOME / "carteira")
).expanduser()

if not DATA_DIR_CONFIGURADA.is_absolute():
    raise ValueError("CARTEIRA_DATA_DIR deve ser um caminho absoluto.")
if DATA_DIR_CONFIGURADA.is_symlink():
    raise ValueError("O diretório de dados não pode ser um link simbólico.")

DATA_DIR = DATA_DIR_CONFIGURADA.resolve()
REPO_DIR = Path(BASE_DIR).resolve()
if (
    DATA_DIR == REPO_DIR
    or REPO_DIR in DATA_DIR.parents
    or DATA_DIR in REPO_DIR.parents
):
    raise ValueError(
        "O diretório de dados não pode ser o repositório nem conter/estar dentro dele."
    )

FOTOS_DIR = str(DATA_DIR / "fotos")
LOG_DIR = str(DATA_DIR / "logs")
GERADOS_DIR = str(DATA_DIR / "gerados")
JSON_PATH = str(DATA_DIR / "associados.json")
LOG_PATH = os.path.join(LOG_DIR, "sistema.log")

# Diretórios privados: somente o usuário local deve ter acesso.
for diretorio in (DATA_DIR, Path(FOTOS_DIR), Path(LOG_DIR), Path(GERADOS_DIR)):
    if diretorio.is_symlink():
        raise ValueError("Diretórios de dados não podem ser links simbólicos.")
    diretorio.mkdir(parents=True, exist_ok=True, mode=0o700)
    if diretorio.resolve() != diretorio.absolute():
        raise ValueError("Diretório de dados resolveu para um caminho inesperado.")
    os.chmod(diretorio, 0o700)

# O timbre institucional é um recurso de modelo, não dado de associado.
# Copiamos uma versão para a área privada porque os templates usam ../fotos.
logo_origem = Path(BASE_DIR) / "fotos" / "Timbre.png"
logo_destino = Path(FOTOS_DIR) / "Timbre.png"
if logo_origem.is_file() and not logo_destino.exists():
    shutil.copy2(logo_origem, logo_destino)
    os.chmod(logo_destino, 0o600)

# =========================================================
# CONFIGURAÇÃO DE LOGGING
# =========================================================

# Formato padrão das mensagens de log.
formatter = logging.Formatter("%(asctime)s [%(levelname)s] [%(module)s] %(message)s")

# Handler responsável por gravar logs em arquivo.
# Quando o arquivo atingir 5 MB será criado um backup
# automaticamente, mantendo até 10 arquivos antigos.
file_handler = RotatingFileHandler(
    LOG_PATH,
    maxBytes=5 * 1024 * 1024,
    backupCount=10,
    encoding="utf-8",
)

file_handler.setFormatter(formatter)
os.chmod(LOG_PATH, 0o600)

# Handler responsável pela exibição dos logs no terminal.
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Configuração global do sistema de logs.
logging.basicConfig(
    level=logging.INFO,
    handlers=[
        file_handler,
        console_handler,
    ],
)

# Marca o instante inicial da execução para cálculo
# do tempo total de processamento.
inicio = time.time()


# =========================================================
# CONFIGURAÇÕES DA APLICAÇÃO
# =========================================================

# Caminho do arquivo JSON contendo os dados dos associados.
# Nome do presidente exibido nos documentos gerados.
PRESIDENTE = "Alex Temoteo da Silva"

# Estrutura utilizada para consolidar métricas da execução.
#
# Campos:
#   total            -> registros carregados do JSON
#   sucesso          -> registros processados com sucesso
#   erros            -> falhas durante o processamento
#   fotos_invalidas  -> fotos inexistentes ou inválidas
#   ids_invalidos    -> registros sem identificador válido
ESTATISTICAS = {
    "total": 0,
    "sucesso": 0,
    "erros": 0,
    "fotos_invalidas": 0,
    "ids_invalidos": 0,
}


# =========================================================
# UTILITÁRIOS
# =========================================================
#
# Funções auxiliares utilizadas em diversas etapas do
# processamento, incluindo validação de arquivos,
# leitura de dados e persistência de conteúdo.
#


def validar_foto(nome_foto: str) -> bool:
    """Valida existência, tipo, extensão e localização segura da foto."""
    if not isinstance(nome_foto, str) or not nome_foto.strip():
        logging.warning("Foto não informada.")
        return False

    extensoes_permitidas = {".jpg", ".jpeg", ".png"}
    pasta_fotos = Path(FOTOS_DIR).resolve()
    nome = Path(nome_foto)
    if nome.is_absolute() or nome.name != nome_foto or nome_foto in {".", ".."}:
        logging.warning("Nome de foto inválido.")
        return False
    caminho_original = pasta_fotos / nome_foto
    if caminho_original.is_symlink():
        logging.warning("Foto por link simbólico não é permitida.")
        return False
    caminho = caminho_original.resolve()

    # Impede caminhos absolutos e tentativas de sair da pasta fotos.
    if caminho.parent != pasta_fotos:
        logging.warning("Caminho de foto inválido.")
        return False

    if caminho.suffix.lower() not in extensoes_permitidas:
        logging.warning("Extensão de foto não permitida.")
        return False

    if not caminho.is_file():
        logging.warning("Foto ausente ou inválida.")
        return False

    os.chmod(caminho, 0o600)
    return True


def validar_id(identificador) -> bool:
    """Aceita IDs numéricos ou alfanuméricos seguros para nomes de arquivo."""
    if identificador is None:
        return False
    return bool(re.fullmatch(r"[A-Za-z0-9_-]+", str(identificador)))


def salvar_arquivo(caminho: str, conteudo: str) -> None:
    """
    Salva conteúdo textual em um arquivo.

    Args:
        caminho: Caminho completo do arquivo.
        conteudo: Conteúdo a ser gravado.
    """
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if caminho.parent.is_symlink() or caminho.parent.resolve() != caminho.parent.absolute():
        raise ValueError("Diretório de saída inválido.")
    if caminho.is_symlink():
        raise ValueError("Não é permitido sobrescrever um link simbólico.")
    # O_NOFOLLOW protege contra troca do arquivo por symlink entre a checagem e a abertura.
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0)
    descritor = os.open(caminho, flags, 0o600)
    with os.fdopen(descritor, "w", encoding="utf-8") as f:
        f.write(conteudo)
    os.chmod(caminho, 0o600)

    logging.debug("Arquivo salvo em área privada.")


def carregar_associados_json() -> list:
    """
    Carrega os dados dos associados a partir do arquivo JSON.

    Returns:
        Lista de associados carregados.

    Raises:
        FileNotFoundError:
            Caso o arquivo de dados não exista.

        json.JSONDecodeError:
            Caso o conteúdo do JSON esteja inválido.
    """
    logging.info("Lendo arquivo JSON...")

    arquivo_dados = Path(JSON_PATH)
    if arquivo_dados.is_symlink():
        raise ValueError("O arquivo de dados não pode ser um link simbólico.")
    if not arquivo_dados.is_file():
        raise FileNotFoundError(
            f"Arquivo de dados não encontrado em {JSON_PATH}. Consulte docs/INSTALACAO_LOCAL.md."
        )
    os.chmod(arquivo_dados, 0o600)

    with open(arquivo_dados, "r", encoding="utf-8") as f:
        dados = json.load(f)

    if not isinstance(dados, list):
        raise ValueError("O arquivo JSON deve conter uma lista de associados.")

    if not all(isinstance(item, dict) for item in dados):
        raise ValueError("Cada associado no JSON deve ser um objeto.")

    logging.info("%s associados carregados do JSON", len(dados))
    return dados


def carregar_template(nome_arquivo: str) -> str:
    """
    Carrega um arquivo de template LaTeX do diretório templates.

    Args:
        nome_arquivo: Nome do arquivo de template.

    Returns:
        Conteúdo completo do template.
    """
    caminho = os.path.join(BASE_DIR, "templates", nome_arquivo)

    logging.debug("[TEMPLATE] Carregando modelo LaTeX.")

    with open(caminho, "r", encoding="utf-8") as f:
        conteudo = f.read()

    logging.debug(f"[TEMPLATE] {nome_arquivo} carregado ({len(conteudo)} chars)")

    return conteudo


def escape_latex(text: str) -> str:
    """
    Escapa caracteres especiais do LaTeX.

    Converte caracteres reservados pelo LaTeX para suas
    representações seguras, evitando erros de compilação
    ao inserir dados vindos do JSON.

    Exemplos:
        João & Maria -> João \\& Maria
        valor_1 -> valor\\_1

    Args:
        text: Texto a ser sanitizado.

    Returns:
        Texto compatível com LaTeX.
    """

    if not text:
        return ""

    text = str(text)

    # Mapeamento por caractere: evita que substituições posteriores
    # alterem os caracteres inseridos pelas substituições anteriores.
    substituicoes = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(substituicoes.get(caractere, caractere) for caractere in text)


def imprimir_relatorio_final() -> None:
    """
    Exibe no log um resumo da execução.

    O relatório apresenta métricas consolidadas do
    processamento, incluindo quantidade de registros,
    sucessos, erros e validações realizadas.
    """
    separador = "=" * 40

    logging.info(separador)
    logging.info("RESUMO DA EXECUÇÃO")
    logging.info(separador)

    logging.info(f"Associados carregados: {ESTATISTICAS['total']}")

    logging.info(f"Processados com sucesso: {ESTATISTICAS['sucesso']}")

    logging.info(f"Erros: {ESTATISTICAS['erros']}")

    logging.info(f"Fotos inválidas: {ESTATISTICAS['fotos_invalidas']}")

    logging.info(f"IDs inválidos: {ESTATISTICAS['ids_invalidos']}")

    logging.info(separador)


# =========================================================
# RENDERIZAÇÃO (substituição simples de strings)
# =========================================================


def renderizar_frente(template_texto: str, associado: dict) -> str:
    """
    Renderiza o template da frente da carteirinha.

    Substitui os placeholders do template pelos dados do
    associado, aplicando escape de caracteres especiais
    para evitar erros de compilação no LaTeX.

    Placeholders suportados:
        <<nome>>
        <<nascimento>>
        <<cpf>>
        <<rg>>
        <<estado_civil>>
        <<profissao>>
        <<endereco>>
        <<filiado>>
        <<id>>
        <<presidente>>
        <<foto>>

    Observação:
        O campo 'foto' não é escapado, pois representa o
        caminho da imagem utilizada diretamente pelo LaTeX.

    Args:
        template_texto: Conteúdo do template da frente.
        associado: Dicionário contendo os dados do associado.

    Returns:
        str: Template renderizado com os dados substituídos.
    """

    associado_limpo = {
        "nome": escape_latex(associado.get("nome", "")),
        "nascimento": escape_latex(associado.get("nascimento", "")),
        "cpf": escape_latex(associado.get("cpf", "")),
        "rg": escape_latex(associado.get("rg", "")),
        "estado_civil": escape_latex(associado.get("estado_civil", "")),
        "profissao": escape_latex(associado.get("profissao", "")),
        "endereco": escape_latex(associado.get("endereco", "")),
        "filiado": escape_latex(associado.get("filiado", "")),
        "id": escape_latex(associado.get("id", "")),
        "presidente": escape_latex(PRESIDENTE),
        # Caminho da foto utilizado pelo comando
        # \includegraphics do LaTeX.
        # Não deve passar pelo processo de escape.
        "foto": associado.get("foto", ""),
    }

    # Substitui todos os placeholders encontrados
    # no template pelos respectivos valores.
    for chave, valor in associado_limpo.items():
        template_texto = template_texto.replace(
            f"<<{chave}>>",
            str(valor),
        )

    return template_texto


def renderizar_pagamento(template_texto: str, associado: dict) -> str:
    """
    Renderiza o template da página de pagamento da carteirinha.

    Substitui os placeholders do template pelos dados do associado,
    tratando especificamente os campos 'filhos' e 'conjuge', que
    podem vir vazios ou em diferentes formatos.

    Regras de formatação:
        - filhos:
            * Se for lista, cada nome é escapado e separado por linha (\\).
            * Se for string, é usado diretamente após escape.
            * Se vazio, é substituído por "~" (placeholder LaTeX).

        - conjuge:
            * Se existir valor, aplica escape.
            * Se vazio, usa "~".

    Placeholders suportados:
        <<filhos>>
        <<conjuge>>

    Args:
        template_texto: Conteúdo do template de pagamento.
        associado: Dicionário com dados do associado.

    Returns:
        str: Template renderizado com os dados substituídos.
    """

    filhos = associado.get("filhos", [])

    if isinstance(filhos, list) and filhos:
        filhos_tex = r" \\ ".join(escape_latex(filho) for filho in filhos)
    elif isinstance(filhos, str) and filhos.strip():
        filhos_tex = escape_latex(filhos)
    else:
        filhos_tex = "~"

    conjuge = associado.get("conjuge", "")
    conjuge = str(conjuge) if conjuge is not None else ""
    conjuge_tex = escape_latex(conjuge) if conjuge.strip() else "~"

    dados = {
        "filhos": filhos_tex,
        "conjuge": conjuge_tex,
    }

    # Substitui placeholders do template pelos valores formatados
    for chave, valor in dados.items():
        template_texto = template_texto.replace(
            f"<<{chave}>>",
            str(valor),
        )

    return template_texto


def renderizar_main(template_texto: str, conteudo: str) -> str:
    """
    Insere o conteúdo gerado no template principal (main.tex).

    Substitui o placeholder <<conteudo>> pelo conteúdo final
    já renderizado das carteirinhas.

    Args:
        template_texto: Template principal do documento LaTeX.
        conteudo: Bloco completo com as páginas geradas.

    Returns:
        str: Template final pronto para compilação.
    """

    return template_texto.replace("<<conteudo>>", conteudo)


# =========================================================
# GERAÇÃO DE ARQUIVOS
# =========================================================


def gerar_frente(associado: dict, template_texto: str) -> str | None:
    """
    Gera o arquivo LaTeX da frente da carteirinha do associado.

    Processo:
        1. Valida se o associado possui um ID.
        2. Renderiza o template da frente com os dados do associado.
        3. Salva o resultado em um arquivo .tex no diretório de saída.
        4. Registra logs de sucesso ou erro.

    O nome do arquivo gerado segue o padrão:
        frente_<id>.tex

    Args:
        associado: Dicionário com os dados do associado.
        template_texto: Template LaTeX da frente da carteirinha.

    Returns:
        str | None:
            Nome do arquivo gerado em caso de sucesso,
            ou None caso ocorra erro ou ID inválido.

    Observação:
        Falhas são registradas no log e não interrompem
        necessariamente o fluxo geral do sistema.
    """

    try:
        id_ = associado.get("id")

        if not id_:
            logging.error("[FRENTE] Associado sem ID")
            return None

        conteudo = renderizar_frente(template_texto, associado)

        nome_arquivo = f"frente_{id_}.tex"
        caminho = os.path.join(GERADOS_DIR, nome_arquivo)

        salvar_arquivo(caminho, conteudo)

        logging.info("[FRENTE] arquivo gerado com sucesso")

        return nome_arquivo

    except Exception as e:
        logging.error("[FRENTE] Falha ao gerar arquivo.")
        return None


def gerar_pagamento(associado: dict, template_texto: str) -> str | None:
    """
    Gera o arquivo LaTeX da página de pagamento da carteirinha do associado.

    Processo:
        1. Valida se o associado possui um ID.
        2. Renderiza o template de pagamento com os dados do associado
           (incluindo filhos e cônjuge).
        3. Salva o resultado em um arquivo .tex no diretório de saída.
        4. Registra logs de sucesso ou erro.

    O nome do arquivo gerado segue o padrão:
        pagamento_<id>.tex

    Args:
        associado: Dicionário com os dados do associado.
        template_texto: Template LaTeX da página de pagamento.

    Returns:
        str | None:
            Nome do arquivo gerado em caso de sucesso,
            ou None caso ocorra erro ou ID inválido.

    Observação:
        Falhas são registradas no log e não interrompem
        necessariamente o fluxo geral do sistema.
    """

    try:
        id_ = associado.get("id")
        if not id_:
            logging.error("[PAGAMENTO] Associado sem ID")
            return None

        conteudo = renderizar_pagamento(template_texto, associado)
        nome_arquivo = f"pagamento_{id_}.tex"
        caminho = os.path.join(GERADOS_DIR, nome_arquivo)
        salvar_arquivo(caminho, conteudo)

        logging.info("[PAGAMENTO] arquivo gerado com sucesso")
        return nome_arquivo

    except Exception as e:
        logging.error("[PAGAMENTO] Falha ao gerar arquivo.")
        return None


def montar_bloco(id_: str) -> str:
    """
    Monta o bloco LaTeX de exibição da carteirinha.

    Cria duas colunas lado a lado contendo:
        - frente do associado
        - página de pagamento

    O bloco é formatado para impressão, usando minipages
    no LaTeX para manter as duas partes alinhadas na mesma página.

    Args:
        id_: Identificador do associado usado para referenciar
             os arquivos gerados (frente e pagamento).

    Returns:
        str: Bloco LaTeX pronto para inserção no documento principal.
    """

    return f"""
\\noindent
\\begin{{minipage}}[t][0.48\\textheight][t]{{0.48\\textwidth}}
    \\input{{frente_{id_}}}
\\end{{minipage}}%
\\begin{{minipage}}[t][0.48\\textheight][t]{{0.48\\textwidth}}
    \\input{{pagamento_{id_}}}
\\end{{minipage}}

\\vspace{{0.5cm}}
"""


# =========================================================
# PROCESSAMENTO PRINCIPAL
# =========================================================


def processar_associados() -> None:
    """
    Executa o fluxo principal de geração das carteirinhas.

    Este é o pipeline central do sistema, responsável por:
        1. Garantir a existência dos diretórios de saída.
        2. Carregar os templates LaTeX (frente, pagamento e main).
        3. Carregar os dados dos associados a partir do JSON.
        4. Processar os associados em pares (2 por página).
        5. Gerar arquivos individuais de frente e pagamento.
        6. Montar o conteúdo final do documento main.tex.
        7. Gerar relatório final de execução.

    Estrutura de processamento:
        - Cada página contém até 2 associados.
        - Para cada associado são gerados dois arquivos:
            * frente_<id>.tex
            * pagamento_<id>.tex
        - Esses arquivos são incluídos no main.tex.

    Tratamento de erros:
        - Erros individuais não interrompem o processamento geral.
        - Falhas são registradas em log e contabilizadas em ESTATISTICAS.

    Efeitos colaterais:
        - Cria arquivos .tex no diretório de saída.
        - Atualiza o dicionário global ESTATISTICAS.
        - Gera o arquivo final main.tex.
        - Escreve logs de execução.
    """

    logging.info("[INIT] Garantindo pastas de saída")
    os.makedirs(GERADOS_DIR, exist_ok=True)

    logging.info("[INIT] Carregando templates")
    template_frente = carregar_template("frente.tex")
    template_pagamento = carregar_template("pagamento.tex")
    template_main = carregar_template("main.tex")

    logging.info("[INIT] Carregando JSON")
    associados = carregar_associados_json()

    # Reinicia métricas para permitir chamadas repetidas no mesmo processo.
    for chave in ESTATISTICAS:
        ESTATISTICAS[chave] = 0

    ESTATISTICAS["total"] = len(associados)
    logging.info("[INIT] Total de associados: %s", len(associados))

    # Validação antecipada: IDs únicos e seguros e fotos válidas.
    ids_encontrados = set()
    associados_validos = []
    for associado in associados:
        identificador = associado.get("id")
        id_texto = str(identificador) if identificador is not None else ""

        if not validar_id(identificador):
            ESTATISTICAS["ids_invalidos"] += 1
            ESTATISTICAS["erros"] += 1
            logging.error("[VALIDAÇÃO] ID ausente ou inválido; registro ignorado.")
            continue

        if id_texto in ids_encontrados:
            ESTATISTICAS["ids_invalidos"] += 1
            ESTATISTICAS["erros"] += 1
            logging.error("[VALIDAÇÃO] ID duplicado; registro ignorado.")
            continue

        ids_encontrados.add(id_texto)

        if not validar_foto(associado.get("foto", "")):
            ESTATISTICAS["fotos_invalidas"] += 1
            ESTATISTICAS["erros"] += 1
            logging.error("[VALIDAÇÃO] Foto inválida; registro ignorado.")
            continue

        associados_validos.append(associado)

    conteudo_main = ""
    i = 0

    while i < len(associados_validos):
        # Cada iteração processa no máximo 2 associados por página.
        par = associados_validos[i : i + 2]
        i += 2

        bloco_pagina = "\\noindent\n"

        for associado in par:
            id_ = associado.get("id", "SEM_ID")
            logging.info("[ASSOCIADO] Processando frente e verso")

            try:
                arquivo_frente = gerar_frente(associado, template_frente)
                arquivo_pagamento = gerar_pagamento(associado, template_pagamento)

                if not arquivo_frente or not arquivo_pagamento:
                    ESTATISTICAS["erros"] += 1
                    logging.error(
                        "[ASSOCIADO] Geração incompleta; registro não incluído no PDF."
                    )
                    continue

                ESTATISTICAS["sucesso"] += 1

                bloco_pagina += f"""
\\begin{{minipage}}[c][0.45\\textheight][c]{{0.48\\textwidth}}
\\input{{frente_{id_}}}
\\end{{minipage}}
\\hspace{{0.04\\textwidth}}
\\begin{{minipage}}[c][0.45\\textheight][c]{{0.48\\textwidth}}
\\input{{pagamento_{id_}}}
\\end{{minipage}}

\\vspace{{0.1cm}}"""

            except Exception as e:
                ESTATISTICAS["erros"] += 1
                logging.exception("[ASSOCIADO] Erro durante geração.")

        bloco_pagina += "\n\\newpage\n"
        conteudo_main += bloco_pagina

    caminho_main = os.path.join(GERADOS_DIR, "main.tex")
    main_renderizado = renderizar_main(template_main, conteudo_main)
    salvar_arquivo(caminho_main, main_renderizado)

    logging.info("[MAIN] main.tex gerado com sucesso!")
    imprimir_relatorio_final()


# =========================================================
# ENTRYPOINT
# =========================================================
if __name__ == "__main__":
    """
    Ponto de entrada do sistema.

    Executa o fluxo principal de geração das carteirinhas:
        1. Inicia o processamento dos associados.
        2. Registra logs de início e fim da execução.
        3. Captura e registra erros globais não tratados.
        4. Garante a geração do relatório final mesmo em caso de falha.

    Garantias:
        - O relatório final sempre será exibido (bloco finally).
        - Erros globais são contabilizados em ESTATISTICAS.
        - O tempo total de execução é registrado no log.

    Observação:
        Este bloco executa apenas quando o arquivo é rodado
        diretamente (não quando importado como módulo).
    """

    try:
        logging.info("Iniciando geração das carteirinhas...")
        processar_associados()
        logging.info("Processo finalizado com sucesso!")

    except Exception as e:
        ESTATISTICAS.setdefault("erros", 0)
        ESTATISTICAS["erros"] += 1

        logging.exception("Erro inesperado durante a execução.")

    finally:
        try:
            imprimir_relatorio_final()
        except Exception as e:
            logging.exception(f"Erro ao gerar relatório final: {e}")

        logging.info(f"Tempo total de execução: {time.time() - inicio:.2f}s")
