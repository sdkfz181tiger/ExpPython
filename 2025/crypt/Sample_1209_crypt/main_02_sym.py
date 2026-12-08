# coding: utf-8

"""
かじるプログラミング_共通/公開鍵暗号アルゴリズム
"""

import hashlib
import util_sym
import util_asym


"""
共通鍵暗号アルゴリズム
"""

# 共通鍵を生成
key = util_sym.generate_key("俺たちの共通鍵!!")

message = "これは、共通鍵暗号で作った秘密のメッセージだよ!!"
encrypted = util_sym.encrypt(message, key)
print("暗号化:", encrypted.hex())
decrypted = util_sym.decrypt(encrypted, key)
print("復号化:", decrypted)
print("==========")
