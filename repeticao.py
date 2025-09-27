numero = int(input("Digite o número que você deseja calcular a tabuada: "))

for i in range(1, 11):
    resultado = numero * i
    print(resultado)

print("AGORA A TABUADA SERÁ FEITA COM UM LAÇO DO TIPO WHILE")
contagem = 1
while contagem < 11:
    resultado = numero * contagem
    print(resultado)
    contagem = contagem + 1