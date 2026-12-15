"""第一课示例：批量计算多台车残值（列表 + 字典 + for 循环）。

折旧规则同 residual.py：每年折 15%，每 10 万公里再折 5%，总折旧上限 90%。

运行方式：
    python batch.py
"""

cars = [
    {"name": "车A", "price": 218000, "km": 62000, "years": 3},
    {"name": "车B", "price": 96000, "km": 145000, "years": 7},
    {"name": "车C", "price": 305000, "km": 28000, "years": 1.5},
]

print(f"{'车型':<6}{'折旧率':>8}{'残值':>14}")
print("-" * 30)

for car in cars:
    dep_year = 0.15 * car["years"]
    dep_km = 0.05 * (car["km"] / 100000)
    dep_total = min(dep_year + dep_km, 0.9)
    value = car["price"] * (1 - dep_total)
    print(f"{car['name']:<6}{dep_total * 100:>7.1f}%{value:>13,.0f}")


git init
git add .
git commit -m "第一课：环境搭建与残值计算器"