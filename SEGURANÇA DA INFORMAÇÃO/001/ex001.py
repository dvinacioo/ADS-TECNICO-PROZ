usuario_correto = "admin"
senha_correta = "Empresa@2026"

tentativas = 0
limite = 3
registros = []

print("=== SISTEMA DE SEGURANÇA ===")

while tentativas < limite:
    usuario = input("Digite o ususuário: ")
    senha = input("Digite a senha: ")

    tentativas += 1

    if usuario == usuario_correto and senha == senha_correta:
        print("Acesso autorizado!")
        registros.append("Acesso autorizado")
        break

    else:
        print("Acesso negado!")
        registros.append("Tentativa de acesso inválida")
        print("Tentativas restantes:", limite - tentativas)

        if tentativas == limite:
            print("Sistema bloquado por segurança!")
            registros.append("Bloqueio do sistema")

print("\n === RELATÓRIO DE SEGURANÇA ===")

for registro in registros:
    print(registro)