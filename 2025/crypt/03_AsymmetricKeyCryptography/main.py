# coding: utf-8

"""
かじるプログラミング_公開鍵暗号アルゴリズム
"""

import utility

# テスト

# 鍵ペアを生成
# 素数例: 11, 13, 17, 23, 29, 31, 37
# p x q = 256以上になる素数を指定する事(utf-8でエンコードしている為)
public_key, private_key = utility.generate_keys(11, 37)
print("公開鍵:", public_key)
print("秘密鍵:", private_key)

# 暗号化
message = "これは、公開鍵暗号で作った秘密のメッセージだよ!!"

encrypted = utility.encrypt_asymmetric(message, public_key)
print("暗号化:", encrypted)

# 復号化
decrypted = utility.decrypt_asymmetric(encrypted, private_key)
print("復号化:", decrypted)
