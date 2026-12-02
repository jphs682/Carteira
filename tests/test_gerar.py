"""Testes unitários do gerador. Todos os arquivos são temporários e fictícios."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

TEMP_ROOT = tempfile.TemporaryDirectory(prefix="carteira-test-")
os.environ["CARTEIRA_DATA_DIR"] = str(Path(TEMP_ROOT.name) / "dados")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gerar  # noqa: E402


class ValidacaoTests(unittest.TestCase):
    def test_id_valido_e_invalido(self):
        self.assertTrue(gerar.validar_id("ABC-123_x"))
        self.assertFalse(gerar.validar_id("../123"))
        self.assertFalse(gerar.validar_id(""))
        self.assertFalse(gerar.validar_id(None))

    def test_escape_latex(self):
        self.assertEqual(gerar.escape_latex("A&B_1"), r"A\&B\_1")
        self.assertEqual(gerar.escape_latex(""), "")

    def test_foto_nao_permite_traversal(self):
        with tempfile.TemporaryDirectory() as pasta:
            gerar.FOTOS_DIR = pasta
            foto = Path(pasta) / "teste.jpg"
            foto.write_bytes(b"imagem ficticia")
            self.assertTrue(gerar.validar_foto("teste.jpg"))
            self.assertFalse(gerar.validar_foto("../teste.jpg"))
            self.assertFalse(gerar.validar_foto(str(foto.resolve())))

    def test_foto_nao_permite_symlink(self):
        with tempfile.TemporaryDirectory() as pasta:
            gerar.FOTOS_DIR = pasta
            alvo = Path(pasta) / "alvo.jpg"
            alvo.write_bytes(b"imagem ficticia")
            link = Path(pasta) / "link.jpg"
            link.symlink_to(alvo)
            self.assertFalse(gerar.validar_foto("link.jpg"))

    def test_arquivo_gerado_com_permissao_privada(self):
        with tempfile.TemporaryDirectory() as pasta:
            destino = Path(pasta) / "saida.tex"
            gerar.salvar_arquivo(str(destino), "conteudo ficticio")
            self.assertEqual(destino.read_text(encoding="utf-8"), "conteudo ficticio")
            self.assertEqual(destino.stat().st_mode & 0o777, 0o600)


if __name__ == "__main__":
    unittest.main()
