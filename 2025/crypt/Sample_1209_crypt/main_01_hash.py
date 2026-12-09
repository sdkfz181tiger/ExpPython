# coding: utf-8

"""
かじるプログラミング_共通/公開鍵暗号アルゴリズム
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