from funcoes import *

print("\n === BEM VINDO TRANSPARATY === \n")


while True:

    usuario = cadastro_usuario()
    if usuario != 'cpf invalido':
        print("\n Usuário Cadastrado com Sucesso \n")

    while True:
            menu_opcoes()
            opcao = input("Qual opção você deseja? ")

            match opcao:
                case "1": recarregar_bilhete(usuario)
                case "2": passar_catraca(usuario)
                case "3": verificar_saldo(usuario)
                case "4": mostrar_extrato(usuario)
                case "5":
                    print("Encerrando o sistema...")
                    break
                case _:
                    print("Opção Inválida")
                    continue                 
    break

