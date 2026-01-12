import pytest
from maytok_utils import strings
@pytest.mark.parametrize("input,expected", [
    ("  hello  ", "hello"),
    ("", ""),
    (None, ""),
    (b"  bytes  ", "bytes"),
    (b"invalido\xff", "invalido�"),  # bytes with invalid sequence -> replacement char
    (123, ""),
    ([], ""),
])
def test_strip_or_empty_various(input, expected):
    assert strings.strip_or_empty(input) == expected
def test_x_str_is_alias():
    assert strings.x_str is not None
    assert strings.x_str("  a ") == strings.strip_or_empty("  a ")
def test_random_string_length_and_charset():
    s = strings.random_string(10)
    assert len(s) == 10
    assert all(c.islower() or c.isdigit() for c in s)
def test_to_base36():
    assert strings.to_base36(0) == "0"
    assert strings.to_base36(1) == "1"
    assert strings.to_base36(35) == "z"
    assert strings.to_base36(36) == "10"
