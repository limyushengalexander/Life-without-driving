"""Romanize the official kana readings of stop names (modified Hepburn), for showing names to English readers.

This is a reading, not a translation: ベイシアモール入口 becomes "Beishiamōruiriguchi", not "Beisia Mall entrance".
The readings in the data have no word breaks, so only digits are split off. Unknown characters are kept as they are.
"""

from __future__ import annotations

import re
from functools import lru_cache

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
    """Add display readings once, preserving existing labels, URLs and technical tokens.

    One longest-match pass avoids replacing a shorter area name inside a stop name
    or inside a label that was just added. This does not change source evidence.
    """
    items = tuple(sorted((name, reading) for name, reading in readings.items()
                         if isinstance(name, str) and name and isinstance(reading, str) and reading))
    if not items:
        return text
    pattern, labels = _name_pattern(items)
    return pattern.sub(lambda match: labels[match.group("name")] if match.group("name") else match.group(0), text)


@lru_cache(maxsize=16)
def _name_pattern(items):
    labels = {name: f"{kana_to_romaji(reading)} ({name})" for name, reading in items}
    existing = "|".join(re.escape(value) for value in sorted(labels.values(), key=len, reverse=True))
    names = "|".join(re.escape(name) for name in sorted(labels, key=len, reverse=True))
    token = r"[^\s<>\[\]{}()\"']"
    protected = (r"https?://[^\s<>\"']+|" + token + "*_" + token + "*|"
                 + r"(?:outing|result|comparison|groups|baseline)\." + token + "+")
    return re.compile("(?:" + existing + ")|(?:" + protected + ")|(?P<name>" + names + ")"), labels


def group_readings(readings: dict[str, str]) -> dict[str, str]:
    """Add readings for app grouping labels only when their source stop readings match.

    These are derived labels for this app's groups, not official district translations.
    Each entry names the exact GTFS stop reading supporting its components.
    """
    derived = {
        "秋間": ("あきま", {"秋間公民館前": "あきまこうみんかんまえ"}),
        "みのりが丘": ("みのりがおか", {"みのりが丘３番街": "みのりがおか３ばんがい"}),
        "遠丸・城下": ("とおまる・じょうか", {"遠丸団地": "とおまるだんち", "城下橋": "じょうかばし"}),
        "原市": ("はらいち", {"原市小前": "はらいちしょうまえ"}),
        "磯部": ("いそべ", {"磯部駅": "いそべえき"}),
        "松井田": ("まついだ", {"松井田四つ角": "まついだよつかど"}),
    }
    merged = dict(readings)
    for name, (reading, sources) in derived.items():
        if all(readings.get(source) == expected for source, expected in sources.items()):
            merged.setdefault(name, reading)
    return merged
