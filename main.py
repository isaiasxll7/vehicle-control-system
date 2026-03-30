veiculos = []

def validar_placa(placa):
    if len(placa) == 7:
        return True
    else:
        return False

def cadastrar_veiculo():
    placa = input("Digite a placa do veículo: ").upper()
    
    if not validar_placa(placa):
        print("❌ Placa inválida! Deve ter 7 caracteres.")
        return
    
    modelo = input("Digite o modelo do veículo: ")
    status = input("Status (Aprovado/Pendente): ")

    veiculo = {
        "placa": placa,
        "modelo": modelo,
        "status": status
    }

    veiculos.append(veiculo)
    print("✅ Veículo cadastrado com sucesso!")

def listar_veiculos():
    if not veiculos:
        print("⚠️ Nenhum veículo cadastrado.")
        return

    print("\n📋 Lista de Veículos:")
    for v in veiculos:
        print(f"Placa: {v['placa']} | Modelo: {v['modelo']} | Status: {v['status']}")

def menu():
    while True:
        print("\n===== SISTEMA DE VEÍCULOS =====")
        print("1 - Cadastrar veículo")
        print("2 - Listar veículos")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_veiculo()
        elif opcao == "2":
            listar_veiculos()
        elif opcao == "3":
            print("Saindo do sistema...")
            break
        else:
            print("❌ Opção inválida!")

menu()
