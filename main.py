import hashlib
import secrets
import string


while True:

    print()
    print("================================")
    print("       DRK CYBER TOOLKIT")
    print("================================")
    print()
    print("[1] Analisador de senha")
    print("[2] Gerador de hash")
    print("[3] Gerador de senha")
    print("[0] Sair")
    print()

    opcao = input("Escolha uma opção: ")

    print()

    # ==============================
    # 1 - ANALISADOR DE SENHA
    # ==============================

    if opcao == "1":

        senha = input("Digite uma senha para analisar: ")

        tamanho = len(senha)

        tem_maiuscula = any(c.isupper() for c in senha)
        tem_minuscula = any(c.islower() for c in senha)
        tem_numero = any(c.isdigit() for c in senha)
        tem_especial = any(not c.isalnum() for c in senha)

        pontuacao = 0

        if tamanho >= 8:
            pontuacao += 1

        if tem_maiuscula:
            pontuacao += 1

        if tem_minuscula:
            pontuacao += 1

        if tem_numero:
            pontuacao += 1

        if tem_especial:
            pontuacao += 1

        if pontuacao <= 2:
            forca = "FRACA"

        elif pontuacao <= 4:
            forca = "MEDIA"

        else:
            forca = "FORTE"

        print()
        print("===== ANÁLISE DA SENHA =====")
        print()
        print(f"Tamanho:            {tamanho} caracteres")
        print(f"Letra maiúscula:    {'OK' if tem_maiuscula else 'NAO'}")
        print(f"Letra minúscula:    {'OK' if tem_minuscula else 'NAO'}")
        print(f"Número:             {'OK' if tem_numero else 'NAO'}")
        print(f"Caractere especial: {'OK' if tem_especial else 'NAO'}")
        print()
        print(f"Pontuação: {pontuacao}/5")
        print(f"Força: {forca}")

    # ==============================
    # 2 - GERADOR DE HASH
    # ==============================

    elif opcao == "2":

        texto = input("Digite o texto que deseja transformar em hash: ")

        hash_sha256 = hashlib.sha256(texto.encode()).hexdigest()

        print()
        print("===== SHA-256 =====")
        print(hash_sha256)

    # ==============================
    # 3 - GERADOR DE SENHA
    # ==============================

    elif opcao == "3":

        print("===== GERADOR DE SENHA =====")
        print()

        try:
            tamanho = int(input("Digite o tamanho da senha: "))

            if tamanho <= 0:
                print()
                print("❌ O tamanho deve ser maior que zero.")

                continue

        except ValueError:
            print()
            print("❌ Digite apenas um número válido.")

            continue

        print()
        print("Incluir:")
        print("[1] Letras maiúsculas")
        print("[2] Letras minúsculas")
        print("[3] Números")
        print("[4] Caracteres especiais")
        print()

        escolhas = input("Digite as opções desejadas (ex: 1234): ")

        caracteres = ""

        if "1" in escolhas:
            caracteres += string.ascii_uppercase

        if "2" in escolhas:
            caracteres += string.ascii_lowercase

        if "3" in escolhas:
            caracteres += string.digits

        if "4" in escolhas:
            caracteres += string.punctuation

        if caracteres == "":
            print()
            print("❌ Você não selecionou nenhum tipo de caractere!")

            continue

        senha = ''.join(
            secrets.choice(caracteres)
            for _ in range(tamanho)
        )

        print()
        print("===== SENHA GERADA =====")
        print(senha)
    # ==============================
    # 0 - SAIR
    # ==============================

    elif opcao == "0":

        print("Encerrando o DRK Cyber Toolkit...")
        break

    # ==============================
    # OPÇÃO INVÁLIDA
    # ==============================

    else:

        print("Opção inválida!")