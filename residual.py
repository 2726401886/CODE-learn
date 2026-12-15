"""第一课示例：二手车残值快算器（单台，交互输入）。

折旧规则：每年折 15%，每 10 万公里再折 5%，总折旧上限 90%。

运行方式：
    python residual.py
"""

print("=== 二手车残值快算器 ===")

price = float(input("新车购置价（元）："))
km = float(input("行驶里程（公里）："))
years = float(input("已使用年限（年）："))

# 简化折旧规则：每年折 15%，每 10 万公里再折 5%，总折旧不超过 90%
dep_year = 0.15 * years
dep_km = 0.05 * (km / 100000)
dep_total = min(dep_year + dep_km, 0.9)

value = price * (1 - dep_total)
print(f"总折旧率：{dep_total * 100:.1f}%")
print(f"估算残值：{value:,.2f} 元")

# 成新率分档
if dep_total < 0.3:
    print("成新率：高")
elif dep_total < 0.6:
    print("成新率：中等")
else:
    print("成新率：低")
