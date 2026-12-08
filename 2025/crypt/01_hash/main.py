# coding: utf-8

"""
かじるプログラミング_ハッシュ関数
"""

import hashlib

# 変換前の文字列
text = "今日はハッシュ関数について勉強するぞ!!"

# bytes配列に変換
encoded = text.encode("utf-8")

# ダイジェスト
digest = hashlib.sha256(encoded).hexdigest()

print(f"変換前:{text}")
print(f"bytes配列:{encoded}")
print(f"ダイジェスト:{digest}")
