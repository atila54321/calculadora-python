while True:
    print("\n=== CALCULADORA ===")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "5":
        print("Encerrando calculadora...")
        break

    if opcao not in ["1", "2", "3", "4"]:
        print("❌ Opção inválida!")
        continue

    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if opcao == "1":
            resultado = num1 + num2
            print(f"✅ {num1:.2f} + {num2:.2f} = {resultado:.2f}")

        elif opcao == "2":
            resultado = num1 - num2
            print(f"✅ {num1:.2f} - {num2:.2f} = {resultado:.2f}")

        elif opcao == "3":
            resultado = num1 * num2
            print(f"✅ {num1:.2f} x {num2:.2f} = {resultado:.2f}")

        elif opcao == "4":
            if num2 == 0:
                print("❌ Não é possível dividir por zero!")
            else:
                resultado = num1 / num2
                print(f"✅ {num1:.2f} ÷ {num2:.2f} = {resultado:.2f}")

    except ValueError:
        print("❌ Erro: digite apenas números!")