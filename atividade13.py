# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.
notas = []
for i in range(3):
    nota = float(input(f"Digite a {i + 1} nota: "))
    notas.append(nota)
media = sum(notas) / len(notas)
print("As notas digitadas foram:", notas)
print("A média das notas é:", media)