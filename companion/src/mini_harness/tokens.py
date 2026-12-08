"""A declared token proxy, so every context in this package is measured the same way.

``count_tokens`` is **a proxy, not a tokenizer.** Real tokenizers are learned from data, differ by
vendor and by language, and split the same sentence into different counts. This proxy is a fixed
rule anyone can read:

- a run of letters counts one token per six letters, rounded up ("refund" is 1, "compaction" 2);
- a run of digits counts one token per three digits, rounded up ("18342" is 2);
- a run of other visible characters (punctuation, symbols, underscores) counts one token per two
  characters, rounded up ("," is 1, the JSON joint ``":`` is 1, ``"}}`` is 2), since real
  tokenizers merge common punctuation pairs and JSON would otherwise be overcounted against prose;
- whitespace counts 0.

On this repository's prose it gives about 1.6 to 1.8 tokens per word, more where code and markup
are dense. No absolute count in the guide should be read as what any vendor's tokenizer would
produce or bill. The demos compare quantities measured with this one proxy (stable-first against
volatile-first, inline against delegated, one compaction policy against another), so **ratios and
differences are meaningful and absolute counts are not.**

Stdlib-only, **for learning, not production**.
"""

from __future__ import annotations

import re

_LETTERS_PER_TOKEN = 6
_DIGITS_PER_TOKEN = 3
_SYMBOLS_PER_TOKEN = 2
# A letter run, a digit run, or a run of other visible characters (underscore included).
_PIECE = re.compile(r"[^\W\d_]+|\d+|(?:[^\w\s]|_)+")


def count_tokens(text: str) -> int:
    """Count tokens with the package's declared proxy (see the module docstring).

    Parameters
    ----------
    text : str
        Any text. Whitespace is free; letters, digits and other characters are counted.

    Returns
    -------
    int
        The proxy count, ``>= 0``. Deterministic: the same text always gives the same count.

    Raises
    ------
    TypeError
        ``text`` is not a string.

    Examples
    --------
    >>> count_tokens("Refund order 18342, please.")   # Refund, order, 183|42, ",", please, "."
    7
    >>> count_tokens("compaction")                    # ten letters: two six-letter pieces
    2
    >>> count_tokens('{"id": "7"}')                   # {" id ": " 7 "}
    6
    >>> count_tokens("   ")
    0
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, got {type(text).__name__}: {text!r}")
    total = 0
    for piece in _PIECE.findall(text):
        if piece[0].isdigit():
            total += -(-len(piece) // _DIGITS_PER_TOKEN)
        elif piece[0].isalpha():
            total += -(-len(piece) // _LETTERS_PER_TOKEN)
        else:
            total += -(-len(piece) // _SYMBOLS_PER_TOKEN)
    return total
