import pytest

import exercices


def test_nom_renseigne():
    assert exercices.NOM.strip() not in ("", "VOTRE NOM"), "Écrivez votre nom dans exercices.py"


def test_vsh_lineaire():
    assert exercices.vsh_lineaire(75, 30, 120) == pytest.approx(0.5)
    assert exercices.vsh_lineaire(30, 30, 120) == pytest.approx(0.0)
    assert exercices.vsh_lineaire(120, 30, 120) == pytest.approx(1.0)
