import os
ARQUIVO = "cardapio.txt"
def carregar_pratos():
    pratos = []
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            for linha in f:
                nome, valor = linha.strip().split(";")
                pratos.append({"nome": nome, "valor": float(valor)})
    return pratos
def salvar_pratos(pratos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        for p in pratos:
            f.write(f"{p['nome']};{p['valor']}\n")
def cadastrar_prato(pratos):
    nome = input("Nome do prato: ").strip()
    if not nome:
        print("Nome não pode ficar vazio!")
        return
    try:
        valor = float(input("Valor do prato (R$): "))
        pratos.append({"nome": nome, "valor": valor})
        salvar_pratos(pratos)
        print(f"{nome} cadastrado com sucesso!")
    except ValueError:
        print("Valor inválido! Digite um número.")
def listar_pratos(pratos):
    if not pratos:
        print("Nenhum prato cadastrado ainda.")
        return
    print("\n===== CARDÁPIO ATUAL =====")
    for i, p in enumerate(pratos, 1):
        print(f"{i}. {p['nome']} - R$ {p['valor']:.2f}")
    print("=" * 32)
def apagar_prato(pratos):
    listar_pratos(pratos)
    if not pratos:
        return
    try:
        indice = int(input("Digite o número do prato para apagar: ")) - 1
        if 0 <= indice < len(pratos):
            removido = pratos.pop(indice)
            salvar_pratos(pratos)
            print(f"{removido['nome']} removido com sucesso!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")

def gerar_relatorio(pratos):
    if not pratos:
        print("Nenhum dado para gerar relatório.")
        return
    total = len(pratos)
    media = sum(p['valor'] for p in pratos) / total
    mais_caro = max(pratos, key=lambda p: p['valor'])
    print("\n===== RELATÓRIO DO CARDÁPIO =====")
    print(f"Total de pratos: {total}")
    print(f"Média de preço: R$ {media:.2f}")
    print(f"Prato mais caro: {mais_caro['nome']} (R$ {mais_caro['valor']:.2f})")
    print("=" * 35)
def menu():
    pratos = carregar_pratos()
    while True:
        print("\n===== SISTEMA DE RESTAURANTE =====")
        print("1 - Cadastrar prato")
        print("2 - Listar pratos")
        print("3 - Apagar prato")
        print("4 - Gerar relatório")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_prato(pratos)
        elif opcao == "2":
            listar_pratos(pratos)
        elif opcao == "3":
            apagar_prato(pratos)
        elif opcao == "4":
            gerar_relatorio(pratos)
        elif opcao == "5":
            print("Saindo do sistema... Até logo!")
            break
        else:
            print("Opção inválida, tente novamente.")
if __name__ == "__main__":
    menu()
