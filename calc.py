dispw = 15
def update_disp(text):
    text = str(text)
    if len (text) > dispw:
        text = text[:dispw]
    else:
        text = text.ljust(dispw)
    return text
    

calc1 = """
|  _________________  |
| |                 | |
| |_________________| |
|  __ __ __ __ __ __  |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|"""
def show_disp(text):
    text  = update_disp(text)
    calc2 = f"""
|  _________________  |
| |{text}  | |
| |_________________| |
"""
    print(calc2)
print(calc1)
def add(a, b):
    return a+b
def substract(a, b):
    return a-b
def multiply(a, b):
    return(a*b)
def div(a, b):
    return(a/b)
def modulo(a,b):
    return a%b
def power(a, b):
    return a**b
def root(a, b):
    return a**(1/b)

calc = {
    "+": add,
    "-": substract,
    "*": multiply,
    "/": div,
    "%": modulo,
    "**": power,
    "root": root
}

for vap in calc.keys():
    print (vap)
while True:
    choice = input("enter choice (+, -, *, / ,  %, ^, root)\n")
    if choice in  ('+', '-', '*', '/' ,  '%', '^', "root"):
        try:
            num1 = float(input("masukkan nilai a\n"))
            num2 = float(input("masukkan nilai b\n"))
        except ValueError:
            print("invalid input")
            continue
        '''
        if choice == "+":
            print(num1, " + ", num2, " = ", add(num1, num2))
        elif choice == "-":
            print(num1, " - ", num2, " = ", substract(num1, num2))
        elif choice == "*":
            print(num1, " x ", num2, " = ", multiply(num1, num2))
        elif choice == "/":
            print(num1, " / ", num2, " = ", div(num1, num2))
        elif choice == "%":
            print(num1, " % ", num2, " = ", modulo(num1, num2))
        elif choice == "^":
            print(num1, " ^ ", num2, " = ", power(num1, num2))
        elif choice == "root":
            print(num1, " root ", num2, " = ", root(num1, num2))
        '''
        result = calc[choice](num1, num2)
        show_disp(result)
        cond = input("apakah lanjut ke perhitungan selanjutnya? (yes/no)")
        if cond == "no":
            break
    else:
        print("invalid input")
