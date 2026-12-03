# SCCM4910 lab project - a four-operation calculator

def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b != 0:
        return a / b
    else:
        return "Error"

def CircleArea(r):
    if r >= 0:
        return 3.14 * r * r
    else:
        return "Error"

def main():
    while True:
        a = float(input("First number: "))
        op = input("Operator (+ - * /): ")
        b = float(input("Second number: "))

        result = "ERROR"
        if op == "+":
            result = add(a,b)
        elif op == "-":
            result = subtract(a,b)
        elif op == "*":
            result = multiply(a,b)
        elif op == "/":
            result = divide(a,b)
        else:
            print("Unknown operator: ", op)
            break

        print("Result: ", result)

if __name__ == "__main__":
    main()
