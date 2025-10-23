# Desenvolvido por: Kauan Gramkow, Pietro Henrique Alegri Stappazzol e Sofia Eduarda Mafra Corrêa

limite_maximo = 50
total_linhas = 0
total_sobrecarregadas = 0
linhas = []

continuar = 's'

while continuar == "s":
    print("\n--- Cadastro de Linha---")

    numero = input("Digite o número da linha: ")
    nome = input("Digite o nome da linha: ")
    passageiro = int(input("Digite a quantidade de passageiros na hora de pico: "))

    if passageiro > limite_maximo:
        situacao = 'SOBRECARREGADA'
        total_sobrecarregadas += 1
        print("> Esta linha está SOBRECARREGADA - precisa de mais ônibus!")
    else:
        situacao = "Normal"
        print(">> Linha com demanda normal.")

    linhas.append([numero, nome, passageiro, situacao])
    total_linhas += 1

    continuar = input("\nDeseja cadastrar outra linha? (s/n): ").lower()

print("\n==== RELATÓRIO FINAL ====")
print("Total de linhas cadastradas:", total_linhas)
print("Total de linhas sobrecarregadas:", total_sobrecarregadas)
print("\nLista de linhas cadastradas:")

for linha in linhas:
    print(f"Linha {linha[0]} - {linha[1]} | Passageiros: {linha[2]} | Status: {linha[3]}")