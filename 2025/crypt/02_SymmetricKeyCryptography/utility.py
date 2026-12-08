# coding: utf-8

"""
かじるプログラミング_共通鍵暗号アルゴリズム
"""

import os
import hashlib

def generate_key(secret_text: str) -> bytes:
    """ 任意の文字列から256bit(32バイト)の共通鍵を生成 """
    return hashlib.sha256(secret_text.encode("utf-8")).digest()


def _keystream(key: bytes, nonce: bytes, length: int) -> bytes:
    """ キーストリームを生成 """
    stream = bytearray()
    counter = 0
    while len(stream) < length:
        block = hashlib.sha256(key + nonce + counter.to_bytes(8, "big")).digest()
        stream.extend(block)
        counter += 1
    return bytes(stream[:length])


def encrypt_symmetric(plaintext: bytes, key: bytes) -> bytes:
    """ 暗号化 """
    nonce = os.urandom(16)
    encoded = plaintext.encode("utf-8")
    ks = _keystream(key, nonce, len(encoded))
    ciphertext = bytes(p ^ k for p, k in zip(encoded, ks))
    return nonce + ciphertext


def decrypt_symmetric(token: bytes, key: bytes) -> bytes:
    """ 複合化 """
    nonce, ciphertext = token[:16], token[16:]
    ks = _keystream(key, nonce, len(ciphertext))
    return bytes(c ^ k for c, k in zip(ciphertext, ks)).decode("utf-8")