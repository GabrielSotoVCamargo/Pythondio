saldo = 1000
saque = 250
limite = 200
conta_especial = True

exp = saldo >= saque and saque <= limite or conta_especial and saldo >= saque
print(exp)  # True



curso = "Curso de Python"
nome_curso = curso
saldo, limite = 200, 200

curso is nome_curso  # True
# para ver o mesmo espaço de memória, podemos usar o id() para ver o endereço de memória
curso is not nome_curso  # False

saldo is limite  # False



curso = "Curso de Python"
frutas = ["maçã", "banana", "laranja"]
saque = [250, 100, 50]

"Python" in curso  # True
# é um operador de associação, verifica se o elemento está contido na variável

"Python" not in curso  # False

