"""Romanize the official kana readings of stop names (modified Hepburn), for showing names to English readers.

This is a reading, not a translation: ベイシアモール入口 becomes "Beishiamōruiriguchi", not "Beisia Mall entrance".
The readings in the data have no word breaks, so only digits are split off. Unknown characters are kept as they are.
"""

from __future__ import annotations

import re

_DIGRAPHS = {
    "きゃ": "kya", "きゅ": "kyu", "きょ": "kyo", "ぎゃ": "gya", "ぎゅ": "gyu", "ぎょ": "gyo",
    "しゃ": "sha", "しゅ": "shu", "しょ": "sho", "じゃ": "ja", "じゅ": "ju", "じょ": "jo",
    "ちゃ": "cha", "ちゅ": "chu", "ちょ": "cho", "にゃ": "nya", "にゅ": "nyu", "にょ": "nyo",
    "ひゃ": "hya", "ひゅ": "hyu", "ひょ": "hyo", "びゃ": "bya", "びゅ": "byu", "びょ": "byo",
    "ぴゃ": "pya", "ぴゅ": "pyu", "ぴょ": "pyo", "みゃ": "mya", "みゅ": "myu", "みょ": "myo",
    "りゃ": "rya", "りゅ": "ryu", "りょ": "ryo",
}
_KANA = dict(zip(
    "あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん"
    "がぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽぁぃぅぇぉ",
    ["a", "i", "u", "e", "o", "ka", "ki", "ku", "ke", "ko", "sa", "shi", "su", "se", "so",
     "ta", "chi", "tsu", "te", "to", "na", "ni", "nu", "ne", "no", "ha", "hi", "fu", "he", "ho",
     "ma", "mi", "mu", "me", "mo", "ya", "yu", "yo", "ra", "ri", "ru", "re", "ro", "wa", "o", "n",
     "ga", "gi", "gu", "ge", "go", "za", "ji", "zu", "ze", "zo", "da", "ji", "zu", "de", "do",
     "ba", "bi", "bu", "be", "bo", "pa", "pi", "pu", "pe", "po", "a", "i", "u", "e", "o"],
))
_MACRON = {"a": "ā", "i": "ī", "u": "ū", "e": "ē", "o": "ō"}
_FULLWIDTH_DIGITS = str.maketrans("０１２３４５６７８９", "0123456789")


def _syllables(kana: str) -> list[str]:
    out, i = [], 0
    while i < len(kana):
        pair = kana[i:i + 2]
        if pair in _DIGRAPHS:
            out.append(_DIGRAPHS[pair])
            i += 2
            continue
        out.append(_KANA.get(kana[i], kana[i]))
        i += 1
    return out


def kana_to_romaji(kana: str) -> str:
    syl = _syllables(kana.translate(_FULLWIDTH_DIGITS))
    text = ""
    for k, s in enumerate(syl):
        nxt = syl[k + 1] if k + 1 < len(syl) else ""
        if s == "っ":  # small tsu doubles the next consonant (ch -> tch)
            text += "t" if nxt.startswith("ch") else (nxt[:1] if nxt[:1].isalpha() and nxt[:1] not in "aiueo" else "")
        elif s == "ー":  # long vowel mark: macron on the previous vowel
            if text and text[-1] in _MACRON:
                text = text[:-1] + _MACRON[text[-1]]
        elif s == "n" and nxt[:1] in ("a", "i", "u", "e", "o", "y"):
            text += "n'"
        else:
            text += s
    text = re.sub("ou|oo", "ō", text)
    text = text.replace("uu", "ū")
    text = re.sub(r"\s*(\d+)\s*", r" \1 ", text).strip()
    return text[:1].upper() + text[1:]


def label(name: str, readings: dict[str, str]) -> str:
    """'みのりが丘３番街' -> 'Minorigaoka 3 bangai (みのりが丘３番街)'. Names without a reading stay as they are."""
    reading = readings.get(name)
    return f"{kana_to_romaji(reading)} ({name})" if reading else name


def relabel(text: str, readings: dict[str, str]) -> str:
    """Replace every stop name in a sentence with its label. Longer names first, so one name inside another is safe."""
    for name in sorted(readings, key=len, reverse=True):
        if name in text:
            text = text.replace(name, f"\0{readings[name]}\1{name}\2")
    return re.sub("\0(.*?)\1(.*?)\2", lambda m: f"{kana_to_romaji(m.group(1))} ({m.group(2)})", text)
