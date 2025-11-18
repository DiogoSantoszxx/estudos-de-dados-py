nota1 = float(input("Digite sua nota:"))   
nota2 = float(input("Digite sua nota:"))
nota3 = float(input("Digite sua nota:"))
nota4 = float(input("Digite sua nota:"))

lista = [nota1,nota2,nota3,nota4]

maior = max(lista)
menor = min(lista)

total = 0
for i in lista:

    total += i

media = total/4

if media >= 6:
    situacao = "aprovado"
else:
    situacao = "Reprovado"

print(f"O(a) estudante obteve uma média de {media}, com a sua maior nota de {maior} pontos e a menor nota de {menor} pontos e foi {situacao}")