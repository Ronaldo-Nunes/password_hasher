from passhash.core import hash_password, verify_password


def test_hash_default_rounds_and_prefix():
    h = hash_password("senha-teste")
    assert h.startswith("$2b$10$")


def test_verify_positive_and_negative():
    pw = "abc123"
    h = hash_password(pw, rounds=10)
    assert verify_password(pw, h)
    assert not verify_password("abc124", h)


def test_reject_over_72_bytes_utf8():
    long_pw = "a" * 73  # ASCII -> 73 bytes
    try:
        _ = hash_password(long_pw)
        assert False, "should have raised"
    except ValueError as e:
        assert "72 bytes" in str(e)
