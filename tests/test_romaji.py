"""Romanizing the official kana readings of stop names (Hepburn), for an English demo.

Expected values worked out by hand with modified Hepburn: long vowels with a macron (ō, ū, and ー after a vowel),
おう and おお as ō, small っ doubles the next consonant, ん before a vowel or y is n'. Readings have no word breaks,
so only digits are split off.
"""

import pytest

from lwd.text.romaji import kana_to_romaji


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
