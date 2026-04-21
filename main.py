import json
import os

ARQUIVO = "dados.json"


def carregar_dados():
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def salvar_dados(usuarios):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(usuarios, arquivo, ensure_ascii=False, indent=4)


def gerar_id(usuarios):
    if not usuarios:
        return 1
    return max(usuario["id"] for usuario in usuarios) + 1


def criar_usuario(usuarios):
    print("\n=== CADASTRAR USUÁRIO ===")
    nome = input("Nome: ").strip()
    email = input("E-mail: ").strip().lower()
    idade = input("Idade: ").strip()

    if not nome or not email or not idade:
        print("Todos os campos são obrigatórios.")
        return

    if not idade.isdigit():
        print("Idade inválida. Digite apenas números.")
        return

    for usuario in usuarios:
        if usuario["email"] == email:
            print("Já existe um usuário cadastrado com esse e-mail.")
            return

    novo_usuario = {
        "id": gerar_id(usuarios),
        "nome": nome,
        "email": email,
        "idade": int(idade)
    }

    usuarios.append(novo_usuario)
    salvar_dados(usuarios)
    print("Usuário cadastrado com sucesso!")


def listar_usuarios(usuarios):
    print("\n=== LISTA DE USUÁRIOS ===")
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    for usuario in usuarios:
        print(
            f"ID: {usuario['id']} | "
            f"Nome: {usuario['nome']} | "
            f"E-mail: {usuario['email']} | "
            f"Idade: {usuario['idade']}"
        )


def buscar_usuario_por_id(usuarios, usuario_id):
    for usuario in usuarios:
        if usuario["id"] == usuario_id:
            return usuario
    return None


def atualizar_usuario(usuarios):
    print("\n=== ATUALIZAR USUÁRIO ===")
    usuario_id = input("Digite o ID do usuário: ").strip()

    if not usuario_id.isdigit():
        print("ID inválido.")
        return

    usuario = buscar_usuario_por_id(usuarios, int(usuario_id))
    if not usuario:
        print("Usuário não encontrado.")
        return

    print("Deixe em branco caso não queira alterar o campo.")
    novo_nome = input(f"Novo nome ({usuario['nome']}): ").strip()
    novo_email = input(f"Novo e-mail ({usuario['email']}): ").strip().lower()
    nova_idade = input(f"Nova idade ({usuario['idade']}): ").strip()

    if novo_email:
        for outro_usuario in usuarios:
            if outro_usuario["email"] == novo_email and outro_usuario["id"] != usuario["id"]:
                print("Já existe outro usuário com esse e-mail.")
                return
        usuario["email"] = novo_email

    if novo_nome:
        usuario["nome"] = novo_nome

    if nova_idade:
        if not nova_idade.isdigit():
            print("Idade inválida.")
            return
        usuario["idade"] = int(nova_idade)

    salvar_dados(usuarios)
    print("Usuário atualizado com sucesso!")


def deletar_usuario(usuarios):
    print("\n=== DELETAR USUÁRIO ===")
    usuario_id = input("Digite o ID do usuário: ").strip()

    if not usuario_id.isdigit():
        print("ID inválido.")
        return

    usuario = buscar_usuario_por_id(usuarios, int(usuario_id))
    if not usuario:
        print("Usuário não encontrado.")
        return

    confirmacao = input(
        f"Tem certeza que deseja excluir {usuario['nome']}? (s/n): "
    ).strip().lower()

    if confirmacao == "s":
        usuarios.remove(usuario)
        salvar_dados(usuarios)
        print("Usuário excluído com sucesso!")
    else:
        print("Exclusão cancelada.")


def mostrar_menu():
    print("\n" + "=" * 35)
    print("   SISTEMA DE CADASTRO - PYTHON")
    print("=" * 35)
    print("1. Cadastrar usuário")
    print("2. Listar usuários")
    print("3. Atualizar usuário")
    print("4. Deletar usuário")
    print("5. Sair")


def main():
    usuarios = carregar_dados()

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            criar_usuario(usuarios)
        elif opcao == "2":
            listar_usuarios(usuarios)
        elif opcao == "3":
            atualizar_usuario(usuarios)
        elif opcao == "4":
            deletar_usuario(usuarios)
        elif opcao == "5":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
