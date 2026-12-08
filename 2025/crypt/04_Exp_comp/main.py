# coding: utf-8

"""
かじるプログラミング_公開鍵暗号アルゴリズム
"""

import hashlib
import util_sym
import util_asym

"""
ハッシュ関数
"""

# 変換前の文字列
message = "今日はハッシュ関数について勉強するぞ!!"

# ダイジェスト
digest = hashlib.sha256(message.encode("utf-8")).hexdigest()

print(f"変換前:{message}")
print(f"ダイジェスト:{digest}")
print("==========")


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


"""
公開鍵暗号アルゴリズム
"""

# 鍵ペアを生成
# 素数例: 11, 13, 17, 23, 29, 31, 37
# p x q = 256以上になる素数を指定する事(utf-8でエンコードしている為)
public_key, private_key = util_asym.generate_keys(11, 37)
print("公開鍵:", public_key)
print("秘密鍵:", private_key)

# 暗号化
message = "これは、公開鍵暗号で作った秘密のメッセージだよ!!"
encrypted = util_asym.encrypt(message, public_key)
print("暗号化:", encrypted)

# 復号化
decrypted = util_asym.decrypt(encrypted, private_key)
print("復号化:", decrypted)
print("==========")
