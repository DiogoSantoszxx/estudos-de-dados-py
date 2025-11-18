nomes = ["joão", "MaRia", "JOSÉ"]
sobrenomes = ["SILVA", "souza", "Tavares"]

nome_completo = []

for i in range(len(sobrenomes)):
    nome_completo.append(nomes[i] + " " + sobrenomes[i])

print(nome_completo)