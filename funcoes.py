

def menu_opcoes():
   print("[1] - Recarregar bilhete \n")
   print("[2] - Passar Catraca \n")
   print("[3] - Ver saldo \n")
   print("[4] - Ver extrato \n")
   print("[5] - Encerrar sistema \n")

def cadastro_usuario():
    nome = input("Digite seu nome completo: \n")
    cpf = input("Digite seu CPF (APENAS NUMEROS): \n")

    if len(cpf) != 11:
        print("CPF INVALIDO")
        return 'cpf invalido'
    else:
        bilhete = {
            "nome": nome,
            "cpf": cpf,
            "saldo": 0,
            "extrato": []
}        
        return bilhete
    
def recarregar_bilhete(bilhete):
    valor = (input("Digite o valor da recarga: R$ "))
    if not valor.isdigit():
        print("Valor inválido! Digite apenas números inteiros")
        return
    valor_f = float(valor)

    if valor_f <= 0:
        print("Valor do depósito deve ser maior que R$ 0")
        return
    bilhete['saldo'] += valor_f

    bilhete['extrato'].append(f"Depósito R$ {valor_f}")
    print("Depósito Realizado com Sucesso")

def passar_catraca(bilhete):
    valor = float(4.40)

    if valor <= 0 or valor > bilhete ['saldo']:
        print("Digite um valor válido!")
        return
    bilhete['saldo'] -= valor
    bilhete['extrato'].append(f"Descontado valor de R$ {valor}")
    print("Catraca Liberada R$ -4,40")


def verificar_saldo(bilhete):
    print(f"Saldo Atual R$ {bilhete['saldo']}")

def mostrar_extrato(bilhete):
    if len(bilhete['extrato']) <= 0:
        print("Nenhuma Movimentação Registrada.")
    else:
        for r in bilhete['extrato']:
            print(r)



