# $ python app.py
# 今日の運勢は... 凶

# $ python app.py
# 今日の運勢は... 大吉

# $ python app.py
# 今日の運勢は... 吉
import random

omikuji = ["大吉", "吉","小吉","中吉" , "凶"]  # 結果リストをまとめて定義する
# index = random.randint(0, len(omikuji) - 1)
# result = omikuji[index]

result = random.choice(omikuji)

print(f"今日の運勢は... {result}")  # これは簡単

