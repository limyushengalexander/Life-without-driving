"""Romanizing the official kana readings of stop names (Hepburn), for an English demo.

Expected values worked out by hand with modified Hepburn: long vowels with a macron (ō, ū, and ー after a vowel),
おう and おお as ō, small っ doubles the next consonant, ん before a vowel or y is n'. Readings have no word breaks,
so only digits are split off.
"""

import pytest

from lwd.text.romaji import group_readings, kana_to_romaji, relabel


@pytest.mark.parametrize(
    "kana, expected",
    [
        ("みのりがおか３ばんがい", "Minorigaoka 3 bangai"),  # real stop: みのりが丘３番街
        ("べいしあもーるいりぐち", "Beishiamōruiriguchi"),  # real stop: ベイシアモール入口
        ("あんなか4ちょうめ", "Annaka 4 chōme"),  # real stop
        ("あんなかこうみんかんまえ", "Annakakōminkanmae"),  # real stop: no word breaks in the data
        ("がっこう", "Gakkō"),
        ("きんえん", "Kin'en"),
        ("しゅうてん", "Shūten"),
    ],
)
def test_kana_to_romaji(kana, expected):
    assert kana_to_romaji(kana) == expected


def test_unknown_characters_are_kept_not_dropped():
    assert kana_to_romaji("えきＡ") == "EkiＡ"


def test_sentence_labels_use_longest_name_once_and_are_idempotent():
    readings = {"安中": "あんなか", "安中駅": "あんなかえき", "病院": "びょういん"}
    expected = "From Annakaeki (安中駅) to Byōin (病院), in Annaka (安中)."
    assert relabel("From 安中駅 to 病院, in 安中.", readings) == expected
    assert relabel(expected, readings) == expected


def test_sentence_labels_preserve_urls_technical_ids_and_existing_labels():
    readings = {"安中駅": "あんなかえき"}
    text = "Annakaeki (安中駅): trip 2平日土曜_安中駅_系統1102; https://example.org/安中駅?x=1; then 安中駅."
    assert relabel(text, readings) == text.removesuffix("安中駅.") + "Annakaeki (安中駅)."
    assert readings == {"安中駅": "あんなかえき"}


def test_sentence_labels_do_not_invent_missing_readings_or_treat_names_as_regex():
    assert relabel("Unknown 秋間; A+B.", {"A+B": "えき"}) == "Unknown 秋間; Eki (A+B)."
    assert relabel("Unknown 秋間", {}) == "Unknown 秋間"


def test_group_display_readings_require_exact_source_readings_and_do_not_mutate_them():
    sources = {"秋間公民館前": "あきまこうみんかんまえ", "みのりが丘３番街": "みのりがおか３ばんがい",
               "遠丸団地": "とおまるだんち", "城下橋": "じょうかばし", "原市小前": "はらいちしょうまえ",
               "磯部駅": "いそべえき", "松井田四つ角": "まついだよつかど"}
    original = dict(sources)
    expected = {"秋間": "あきま", "みのりが丘": "みのりがおか", "遠丸・城下": "とおまる・じょうか",
                "原市": "はらいち", "磯部": "いそべ", "松井田": "まついだ"}
    merged = group_readings(sources)
    assert merged == {**sources, **expected}
    assert sources == original
    assert relabel("磯部駅 and 磯部", merged) == "Isobeeki (磯部駅) and Isobe (磯部)"
    for missing, area in (("秋間公民館前", "秋間"), ("みのりが丘３番街", "みのりが丘"),
                          ("遠丸団地", "遠丸・城下"), ("城下橋", "遠丸・城下"), ("原市小前", "原市"),
                          ("磯部駅", "磯部"), ("松井田四つ角", "松井田")):
        partial = {name: reading for name, reading in sources.items() if name != missing}
        assert area not in group_readings(partial)
        assert area not in group_readings({**sources, missing: "different official reading"})
    assert group_readings({**sources, "秋間": "provided reading"})["秋間"] == "provided reading"
