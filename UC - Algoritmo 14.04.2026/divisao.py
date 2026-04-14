x = float(input("Digite o primeiro número: "))
y = float(input("Digite o segundo número: "))

print(x / y)

def divisao(x, y):
    try:
        resultado = x / y
        return resultado
    except ZeroDivisionError:
        print("Não divida por zero!")

print(f"10 / 2 = {divisao(10, 2)}")
print(f"10 / 0 = {divisao(10, 0)}")
print(f"5 / 5 = {divisao(5, 5)}")