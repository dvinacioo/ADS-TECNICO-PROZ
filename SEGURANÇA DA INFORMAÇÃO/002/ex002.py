senha = input("Digite sua senha: ")

if (len(senha) >= 12
    and any(c.isupper() for c in senha)
    and any(c.islower() for c in senha)
    and any(c.isdigit() for c in senha)
    and any(c in "!@#$%&*" for c in senha)):

    print("Senha aprovada!")

else:
    print("Senha reprovada! Não atende aos requisitos")