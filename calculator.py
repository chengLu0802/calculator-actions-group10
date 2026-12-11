"""簡易計算機：支援 + - * /"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a + b   # BUG: 故意示範讓 CI 抓到錯誤


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("除數不可為 0")
    return a / b


def calculate(a, op, b):
    ops = {"+": add, "-": subtract, "*": multiply, "/": divide}
    if op not in ops:
        raise ValueError(f"不支援的運算子: {op}")
    return ops[op](a, b)


if __name__ == "__main__":
    a = float(input("第一個數字: "))
    op = input("運算子 (+ - * /): ").strip()
    b = float(input("第二個數字: "))
    try:
        print("結果 =", calculate(a, op, b))
    except (ZeroDivisionError, ValueError) as e:
        print("錯誤:", e)
