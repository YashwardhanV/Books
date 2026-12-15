import secrets
import time

import jwt

issuer = "lab-issuer"
audience = "reader-lab"
key = secrets.token_bytes(48)
api_key = secrets.token_urlsafe(32)


def issue() -> str:
    now = int(time.time())
    claims = dict(
        iss=issuer,
        aud=audience,
        sub="reader",
        iat=now,
        exp=now + 60,
    )
    return jwt.encode(claims, key, algorithm="HS256")


def principal(header: str) -> str:
    scheme, _, token = header.partition(" ")
    if scheme == "Key" and secrets.compare_digest(
        token, api_key
    ):
        return "reader"
    if scheme != "Bearer":
        raise ValueError("unknown credential")
    data = jwt.decode(
        token,
        key,
        algorithms=["HS256"],
        issuer=issuer,
        audience=audience,
        options={
            "require": [
                "sub",
                "exp",
                "iat",
                "iss",
                "aud",
            ]
        },
    )
    return str(data["sub"])


if __name__ == "__main__":
    print(principal("Key " + api_key))
    print(principal("Bearer " + issue()))
