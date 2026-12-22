"""Janela Tkinter com uma BD temporária. Ignorado onde não há ecrã (ex.: CI)."""

import pytest

tk = pytest.importorskip("tkinter")

from gestao_manutencao import Aplicacao  # noqa: E402
from repositorio import RepositorioManutencao  # noqa: E402


@pytest.fixture
def app(tmp_path):
    try:
        root = tk.Tk()
    except tk.TclError:
        pytest.skip("sem ecrã disponível")
    root.withdraw()
    yield Aplicacao(root, RepositorioManutencao(str(tmp_path / "t.db")))
    root.destroy()


def test_nome_numerico_nao_e_convertido(app):
    m = app.repo.adicionar("007", "2026-01-01", 30)
    app.carregar_dados()
    app.tree.selection_set(str(m.id))
    assert app.obter_selecionada().nome_maquina == "007"


def test_concluir_parte_das_notas_do_registo(app):
    m = app.repo.adicionar("Torno", "2026-01-01", 30, notas="óleo")
    app.janela_concluir(m)
    assert app.text_notas.get("1.0", "end").strip() == "óleo"
