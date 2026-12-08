# coding: utf-8

"""
かじるプログラミング_共通鍵暗号アルゴリズム
"""

import utility

# テスト
key = utility.generate_key("俺たちの共通鍵!!")
encrypted = utility.encrypt_symmetric("これは、共通鍵暗号で作った秘密のメッセージだよ!!", key)
print("暗号化:", encrypted.hex())
decrypted = utility.decrypt_symmetric(encrypted, key)
print("復号化:", decrypted)