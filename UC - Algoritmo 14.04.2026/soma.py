a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

print(a + b)

def soma_segura(a, b):
    try:
        resultado = a + b
        return resultado
    except TypeError:
        print("Entrada inválida")
        return 0
    

print(soma_segura(10, 5))
print(soma_segura(10, "5"))
print(soma_segura("a", 5))
print(soma_segura(2.5, 2.5))


