# coding: utf-8

"""
かじるプログラミング_公開鍵暗号アルゴリズム
"""

def generate_keys(p: int, q: int):
    """ 公開鍵と秘密鍵を生成 """

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 17
    d = pow(e, -1, phi)

    public_key = (e, n)
    private_key = (d, n)

    return public_key, private_key


def encrypt_asymmetric(plaintext: str, public_key) -> list:
    """ 公開鍵で暗号化 """

    encoded = plaintext.encode("utf-8")
    e, n = public_key

    # RSA
    ciphertext = []
    for b in encoded:
        c = pow(b, e, n)
        ciphertext.append(c)

    return ciphertext


def decrypt_asymmetric(ciphertext: list, private_key) -> str:
    """ 秘密鍵で復号化 """

    decoded = bytearray()
    d, n = private_key

    # RSA
    for c in ciphertext:
        b = pow(c, d, n)
        decoded.append(b)

    return decoded.decode("utf-8")