"""espaco-invisivel: generate, detect, reveal and remove invisible Unicode characters.

Gere espaços invisíveis (Hangul Filler, espaço de largura zero, braille vazio...) para nicks e
bios, e encontre ou remova caracteres invisíveis escondidos em textos. Sem dependências.
"""
from __future__ import annotations

from dataclasses import dataclass

__version__ = "1.0.0"
__all__ = [
    "InvisibleChar", "TYPES", "ALL_INVISIBLE", "generate", "find", "reveal", "strip", "is_blank",
    "gerar", "detectar", "revelar", "remover", "esta_em_branco", "__version__",
]


@dataclass(frozen=True)
class InvisibleChar:
    id: str
    codepoint: int
    name: str
    note: str

    @property
    def char(self) -> str:
        return chr(self.codepoint)

    @property
    def label(self) -> str:
        return f"U+{self.codepoint:04X}"


#: Types offered by the generator (most compatible first).
TYPES: dict[str, InvisibleChar] = {c.id: c for c in [
    InvisibleChar("hangul", 0x3164, "HANGUL FILLER", "Mais compatível: nicks de Free Fire, Instagram, WhatsApp"),
    InvisibleChar("zwsp", 0x200B, "ZERO WIDTH SPACE", "Espaço de largura zero; quebra de linha invisível"),
    InvisibleChar("zwnj", 0x200C, "ZERO WIDTH NON-JOINER", "Não-juntor de largura zero"),
    InvisibleChar("zwj", 0x200D, "ZERO WIDTH JOINER", "Juntor de largura zero (usado em emojis)"),
    InvisibleChar("wj", 0x2060, "WORD JOINER", "Impede quebra de linha, sem largura"),
    InvisibleChar("braille", 0x2800, "BRAILLE PATTERN BLANK", "Parece um espaço; aceito em muitos apps"),
    InvisibleChar("ideografico", 0x3000, "IDEOGRAPHIC SPACE", "Espaço largo (CJK)"),
    InvisibleChar("hangul-meia", 0xFFA0, "HALFWIDTH HANGUL FILLER", "Versão estreita do Hangul Filler"),
]}

_EXTRA = [
    (0x00A0, "NO-BREAK SPACE"), (0x00AD, "SOFT HYPHEN"), (0x034F, "COMBINING GRAPHEME JOINER"),
    (0x061C, "ARABIC LETTER MARK"), (0x115F, "HANGUL CHOSEONG FILLER"), (0x1160, "HANGUL JUNGSEONG FILLER"),
    (0x180E, "MONGOLIAN VOWEL SEPARATOR"), (0x200E, "LEFT-TO-RIGHT MARK"), (0x200F, "RIGHT-TO-LEFT MARK"),
    (0x202A, "LEFT-TO-RIGHT EMBEDDING"), (0x202B, "RIGHT-TO-LEFT EMBEDDING"), (0x202C, "POP DIRECTIONAL FORMATTING"),
    (0x202D, "LEFT-TO-RIGHT OVERRIDE"), (0x202E, "RIGHT-TO-LEFT OVERRIDE"), (0x202F, "NARROW NO-BREAK SPACE"),
    (0x205F, "MEDIUM MATHEMATICAL SPACE"), (0x2061, "FUNCTION APPLICATION"), (0x2062, "INVISIBLE TIMES"),
    (0x2063, "INVISIBLE SEPARATOR"), (0x2064, "INVISIBLE PLUS"), (0x2066, "LEFT-TO-RIGHT ISOLATE"),
    (0x2067, "RIGHT-TO-LEFT ISOLATE"), (0x2068, "FIRST STRONG ISOLATE"), (0x2069, "POP DIRECTIONAL ISOLATE"),
    (0xFEFF, "ZERO WIDTH NO-BREAK SPACE"),
] + [(cp, "EN/EM SPACE FAMILY") for cp in range(0x2000, 0x200B)]

#: Every invisible or blank-looking code point this library knows (codepoint -> name).
ALL_INVISIBLE: dict[int, str] = {c.codepoint: c.name for c in TYPES.values()}
ALL_INVISIBLE.update({cp: name for cp, name in _EXTRA})


def generate(count: int = 1, kind: str = "hangul") -> str:
    """Return ``count`` invisible characters of one type (see :data:`TYPES`)."""
    if kind not in TYPES:
        raise ValueError(f"tipo desconhecido: {kind!r}; use um de {', '.join(TYPES)}")
    if not isinstance(count, int) or count < 1 or count > 10000:
        raise ValueError("count deve ser um inteiro entre 1 e 10000")
    return TYPES[kind].char * count


def find(text: str) -> list[tuple[int, str, str]]:
    """List invisible characters in ``text`` as ``(index, 'U+XXXX', name)``."""
    return [(i, f"U+{ord(ch):04X}", ALL_INVISIBLE[ord(ch)]) for i, ch in enumerate(text) if ord(ch) in ALL_INVISIBLE]


def reveal(text: str, fmt: str = "[{label}]") -> str:
    """Replace each invisible character with a visible marker such as ``[U+3164]``."""
    return "".join(fmt.format(label=f"U+{ord(ch):04X}", name=ALL_INVISIBLE[ord(ch)]) if ord(ch) in ALL_INVISIBLE
                   else ch for ch in text)


def strip(text: str, keep_spaces: bool = True) -> str:
    """Remove invisible characters. Blank-looking spaces become a normal space if ``keep_spaces``."""
    spacey = {0x00A0, 0x2800, 0x3000, 0x3164, 0xFFA0, 0x202F, 0x205F, *range(0x2000, 0x200B)}
    out = []
    for ch in text:
        cp = ord(ch)
        if cp in ALL_INVISIBLE:
            if keep_spaces and cp in spacey:
                out.append(" ")
            continue
        out.append(ch)
    return "".join(out)


def is_blank(text: str) -> bool:
    """True if ``text`` looks empty: only whitespace and invisible characters."""
    return all(ch.isspace() or ord(ch) in ALL_INVISIBLE for ch in text)


# Portuguese aliases
gerar = generate
detectar = find
revelar = reveal
remover = strip
esta_em_branco = is_blank
