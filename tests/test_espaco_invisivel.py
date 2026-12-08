import os
import subprocess
import sys
from pathlib import Path

import pytest

import espaco_invisivel as ei
from espaco_invisivel.cli import main


def test_generate_default_is_hangul_filler():
    assert ei.generate() == "\u3164"
    assert ei.generate(3, "zwsp") == "\u200b" * 3
    assert ei.gerar is ei.generate


@pytest.mark.parametrize("bad", [0, -1, 10001, "2"])
def test_generate_rejects_bad_count(bad):
    with pytest.raises(ValueError):
        ei.generate(bad)


def test_generate_rejects_bad_type():
    with pytest.raises(ValueError, match="tipo desconhecido"):
        ei.generate(1, "nope")


def test_find_reveal_strip():
    text = "Oi\u200bmundo\u3164!\ufeff"
    assert ei.find(text) == [(2, "U+200B", "ZERO WIDTH SPACE"), (8, "U+3164", "HANGUL FILLER"),
                             (10, "U+FEFF", "ZERO WIDTH NO-BREAK SPACE")]
    assert ei.reveal(text) == "Oi[U+200B]mundo[U+3164]![U+FEFF]"
    assert ei.strip(text) == "Oimundo !"
    assert ei.strip(text, keep_spaces=False) == "Oimundo!"


def test_is_blank():
    assert ei.is_blank(ei.generate(5))
    assert ei.is_blank(" \u2800\u200b")
    assert not ei.is_blank("a\u3164")


def test_every_type_is_detected():
    for t in ei.TYPES.values():
        assert ei.find(t.char)[0][1] == t.label


def test_cli(capsys):
    assert main(["gerar", "2", "-t", "braille", "-n"]) == 0
    assert capsys.readouterr().out == "\u2800\u2800"
    main(["revelar", "a\u200bb"])
    assert capsys.readouterr().out.strip() == "a[U+200B]b"
    main(["tipos"])
    assert "hangul" in capsys.readouterr().out


def test_module_entrypoint_stdin():
    r = subprocess.run([sys.executable, "-m", "espaco_invisivel", "detectar", "-j"], input="x\u3164y",
                       capture_output=True, text=True, check=True,
                       env={**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")})
    assert '"U+3164"' in r.stdout
