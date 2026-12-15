"""第一课课后作业参考实现：多车批量残值计算器。

对应作业三题：
1. 支持连续录入多台车（名称、新车购置价、里程、年限），全部录入后统一表格输出
   各车折旧率与残值，并给出全样本平均残值；
2. 输入保护：用户把数字打成文字（如把 120000 打成 12万）时，用 try/except 拦截，
   提示「请输入数字」并要求重新输入，程序不崩溃、不退出；
3. 可提交到 GitHub（提交由学员本人完成，本文件可直接纳入仓库）。

折旧规则与课上一节 residual.py 保持一致：
    每年折 15%，每 10 万公里再折 5%，总折旧率上限 90%。

运行方式：
    python homework.py
"""

import unicodedata

# ---- 折旧参数：集中定义，方便以后调整规则 ----
DEP_YEAR_RATE = 0.15    # 每年折旧率 15%
DEP_KM_RATE = 0.05      # 每 10 万公里再折 5%
DEP_KM_UNIT = 100000    # 里程折旧的计量单位：10 万公里
DEP_MAX = 0.9           # 总折旧率上限 90%（即至少保留 10% 残值）


def read_number(prompt):
    """读取一个数字；输入不是数字时提示并重新输入，直到拿到合法数字。

    input() 拿到的永远是文本，必须用 float() 转换；
    转换失败会抛 ValueError，用 try/except 接住，循环重问。
    """
    while True:
        raw = input(prompt).strip()
        if raw == "":
            print("  [提示] 不能为空，请输入数字。")
            continue
        try:
            return float(raw)
        except ValueError:
            print(f"  [提示]「{raw}」不是数字，请输入数字，例如 218000")


def read_car(index):
    """录入一台车；车型名称直接回车表示结束录入，返回 None。"""
    name = input(f"第 {index} 台车名称（直接回车结束录入）：").strip()
    if name == "":
        return None
    price = read_number("  新车购置价（元）：")
    km = read_number("  行驶里程（公里）：")
    years = read_number("  已使用年限（年）：")
    # 用字典把一台车的四项数据打包，后面按名字取值，比一堆变量清楚
    return {"name": name, "price": price, "km": km, "years": years}


def calc(car):
    """按课上规则计算折旧率与残值，返回 (总折旧率, 估算残值)。"""
    dep_year = DEP_YEAR_RATE * car["years"]
    dep_km = DEP_KM_RATE * (car["km"] / DEP_KM_UNIT)
    dep_total = min(dep_year + dep_km, DEP_MAX)   # 两项相加后封顶，不能超过 90%
    value = car["price"] * (1 - dep_total)
    return dep_total, value


def disp_width(text):
    """计算字符串在终端里的显示宽度：中文等全角字符占 2 列，英文数字占 1 列。"""
    width = 0
    for ch in text:
        width += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return width


def pad(text, width, align="left"):
    """按显示宽度补空格，保证中英文混排的表格不错位。"""
    space = max(width - disp_width(text), 0)
    if align == "right":
        return " " * space + text
    if align == "center":
        left = space // 2
        return " " * left + text + " " * (space - left)
    return text + " " * space


def print_table(rows):
    """统一输出结果表；rows 为 (车型, 折旧率, 残值) 三元组列表。"""
    headers = ["车型", "折旧率", "残值（元）"]
    widths = [16, 10, 16]
    sep = "-" * (sum(widths) + 2 * (len(widths) - 1))

    print(sep)
    print("  ".join(pad(h, w, "center") for h, w in zip(headers, widths)))
    print(sep)
    for name, dep_total, value in rows:
        print("  ".join([
            pad(name, widths[0]),
            pad(f"{dep_total * 100:.1f}%", widths[1], "right"),
            pad(f"{value:,.2f}", widths[2], "right"),
        ]))
    print(sep)


def main():
    print("=== 多车残值批量计算器（第一课作业） ===")
    print("提示：车型名称直接回车，即结束录入并出结果。\n")

    cars = []
    index = 1
    while True:
        car = read_car(index)
        if car is None:
            break
        cars.append(car)
        index += 1

    if not cars:
        print("没有录入任何车辆，程序结束。")
        return

    rows = [(car["name"],) + calc(car) for car in cars]

    print()
    print(f"共录入 {len(cars)} 台车，总折旧上限 {DEP_MAX * 100:.0f}%：")
    print_table(rows)

    avg_dep = sum(r[1] for r in rows) / len(rows)
    avg_value = sum(r[2] for r in rows) / len(rows)
    print(f"全样本平均折旧率：{avg_dep * 100:.1f}%")
    print(f"全样本平均残值：{avg_value:,.2f} 元")


if __name__ == "__main__":
    main()
