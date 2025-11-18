nota1 = float(input("Digite sua nota:"))   
nota2 = float(input("Digite sua nota:"))
nota3 = float(input("Digite sua nota:"))
nota4 = float(input("Digite sua nota:"))
nota5 = float(input("Digite sua nota:"))

lista = [nota1,nota2,nota3,nota4,nota5]
lista.remove(min(lista))
lista.remove(max(lista))

total = 0

for i in lista:

    total += i

media = total/3


print(f"Nota da manobra: {media}")
