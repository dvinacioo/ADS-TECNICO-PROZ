import hashlib
import os
import hmac

def proteger_senha(senha, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", senha.encode(), salt, 600000
    )

print("=== CADASTRO DE USUÁRIO ===")

usuario = input("Cadastre seu usuário: ")

while True:
    senha = input("Cadastre sua senha: ")

    if (len(senha) >= 12
        and any(c.isupper() for c in senha)
        and any(c.islower() for c in senha)
        and any(c.isdigit() for c in senha)
        and any(c in "!@#$%&*" for c in senha)):

        print("Senha cadastrada com sucesso!")
        break
    else:
        print("Senha não atende aos requisitos!")

salt = os.urandom(16)
senha_protegida = proteger_senha(senha, salt)

print("Hash da senha:", senha_protegida.hex())

print("\n=== SISTEMA DE LOGIN ===")

login = input("Digite seu usuário: ")
senha_login = input("Digite sua senha: ")

hash_login = proteger_senha(senha_login, salt)

if login == usuario and hmac.compare_digest(hash_login, senha_protegida):
    print("Acesso autorizado!")
else:
    print("Acesso negado!")        
