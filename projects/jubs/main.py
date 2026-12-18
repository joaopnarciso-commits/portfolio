import json
import os

PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_GASTOS = os.path.join(PASTA_PROJETO, "gastos.json")

def carregar_gastos():
    if os.path.exists(ARQUIVO_GASTOS):
        with open(ARQUIVO_GASTOS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    return []

def salvar_gastos():
    with open(ARQUIVO_GASTOS, "w", encoding="utf-8") as arquivo:
        json.dump(gastos, arquivo, indent=4, ensure_ascii=False)

gastos = carregar_gastos()

def mostrar_menu():
    print("""
1 - cadastrar gasto
2 - listar gastos
3 - ver total
4 - ver por categoria
0 - sair """)

def calcular_total():
    total = 0
    for descricao, valor, categoria in gastos:
        total= total + valor
    return total

def calcular_por_categoria(categoria_busca):
    total = 0
    for descricao, valor, cat in gastos:
        if cat == categoria_busca:
            total = total + valor
    return total

while True:
    mostrar_menu()
    ler_opcao = input("escolha uma opção: ")

    if ler_opcao == "0":
        print("até logo!")
        salvar_gastos()
        print("Dados salvos. Até logo!")
        break

    elif ler_opcao == "1":
        descricao = input("descrição: ")
        valor = float(input("informe o valor do gasto: "))
        categoria = input("informe a categoria do gasto: ")

        if descricao == "" or categoria == "":
            print("preencha todos os campos!")

        elif valor <= 0:
            print("valor invalido! o valor do gasto precisa ser maior que 0.")
        else:
            print(f"descricao: {descricao}")
            print(f"valor: R$ {valor:.2f}")
            print(f"categoria: {categoria}")

            if valor >= 100:
                print("gasto alto!")
            elif valor >= 50:
                print("gasto médio!")
            else:
                print("gasto baixo!")
            gastos.append((descricao, valor, categoria))
            salvar_gastos()
            print("Gasto cadastrado e salvo com sucesso!")

    elif ler_opcao == "2":
        if len(gastos) == 0:
            print("nenhum gasto cadastrado!")
        else:
            for descricao, valor, categoria in gastos:
                print(f"{descricao}: R$ {valor:.2f} | {categoria}")
            print(f"total de itens: {len(gastos)}")
    
    elif ler_opcao == "3":
        print(f"total de gastos: R$ {calcular_total():.2f}")

    elif ler_opcao == "4":
        categorias = []
        for descricao, valor, categoria in gastos:
            if categoria not in categorias:
                categorias.append(categoria)
        for cat_unica in categorias:
            print(f"{cat_unica}: R$ {calcular_por_categoria(cat_unica):.2f}")

    else:
        print("opção invalida! tente novamente.")