# Módulo de autenticação - Projeto de Software 2026

def autenticar_usuario(usuario, senha):
    if usuario == "admin" and senha == "1234":
        return "Acesso permitido"
    return "Usuário ou senha inválidos"

print(autenticar_usuario("admin", "1234"))
