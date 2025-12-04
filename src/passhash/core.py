from __future__ import annotations

import bcrypt


MIN_ROUNDS = 4
MAX_ROUNDS = 31


def _validate_rounds(rounds: int) -> None:
    if not isinstance(rounds, int):
        raise ValueError("rounds deve ser um inteiro entre 4 e 31")
    if rounds < MIN_ROUNDS or rounds > MAX_ROUNDS:
        raise ValueError("rounds deve estar no intervalo 4..31")


def _ensure_utf8_and_len(password: str) -> bytes:
    try:
        pw_bytes = password.encode("utf-8")
    except Exception as exc:
        raise ValueError("senha inválida: não foi possível codificar em UTF-8") from exc
    if len(pw_bytes) > 72:
        raise ValueError(
            "senha UTF-8 excede 72 bytes suportados pelo bcrypt; reduza ou considere pré-hash explícito"
        )
    return pw_bytes


def hash_password(password: str, rounds: int = 10) -> str:
    """Gera um hash bcrypt ($2b$) para a senha informada.

    - rounds: custo log2 (4..31). Default 10.
    - valida comprimento UTF-8 <= 72 bytes.
    """
    _validate_rounds(rounds)
    pw_bytes = _ensure_utf8_and_len(password)
    salt = bcrypt.gensalt(rounds=rounds)
    hashed = bcrypt.hashpw(pw_bytes, salt)
    return hashed.decode("utf-8")


def verify_password(password: str, hashed: str) -> bool:
    pw_bytes = _ensure_utf8_and_len(password)
    return bcrypt.checkpw(pw_bytes, hashed.encode("utf-8"))
