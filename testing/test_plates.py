from plates import is_valid


def test_start_with_two_letters():
    assert is_valid("CS50") is True
    assert is_valid("C5") is False
    assert is_valid("5CS") is False


def test_length():
    assert is_valid("CS") is True
    assert is_valid("CS50") is True
    assert is_valid("C") is False
    assert is_valid("CS50000") is False


def test_numbers_at_end():
    assert is_valid("CS50") is True
    assert is_valid("CS5A") is False
    assert is_valid("AAA222") is True
    assert is_valid("AAA22A") is False


def test_no_leading_zero_in_numbers():
    assert is_valid("CS05") is False
    assert is_valid("CS50") is True


def test_no_punctuation():
    assert is_valid("CS.50") is False
    assert is_valid("CS-50") is False
    assert is_valid("CS 50") is False
