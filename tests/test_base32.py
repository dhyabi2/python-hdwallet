#!/usr/bin/env python3

import pytest

from hdwallet.libs.base32 import (
    decode, encode, encode_no_padding
)


NANO_ALPHABET: str = "13456789abcdefghijkmnopqrstuwxyz"
FILECOIN_ALPHABET: str = "abcdefghijklmnopqrstuvwxyz234567"


def test_base32():

    assert encode("00ff10") == "AD7RA==="
    assert decode("AD7RA===") == "00ff10"
    assert decode("AD7RA") == "00ff10"

    assert encode_no_padding("00ff10", NANO_ALPHABET) == "15zj1"
    assert decode("15zj1", NANO_ALPHABET) == "00ff10"

    assert encode_no_padding("00ff10", FILECOIN_ALPHABET) == "ad7ra"
    assert decode("ad7ra", FILECOIN_ALPHABET) == "00ff10"


def test_base32_decode_rejects_characters_outside_custom_alphabet():

    # Standard Base32 characters that are not in the custom alphabet must not be
    # decoded with their standard values ("A" = 0 = "1", "R" = 17 = "j" for Nano)
    for data in ["A5zj1", "15zR1", "15z21"]:
        with pytest.raises(ValueError, match="Invalid Base32 string"):
            decode(data, NANO_ALPHABET)

    for data in ["AD7RA", "ad7rA"]:
        with pytest.raises(ValueError, match="Invalid Base32 string"):
            decode(data, FILECOIN_ALPHABET)

    with pytest.raises(ValueError, match="Invalid Base32 string"):
        decode("05zj1", NANO_ALPHABET)
