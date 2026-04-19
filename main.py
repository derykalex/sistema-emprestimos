from emprestimos import Sistema

def main():
    sistema = Sistema()

    while True:
        print("\n1-Registrar  2-Devolver  3-Atrasados  0-Sair")
        op = input("Opção: ")

        if op == "1":
            sistema.registrar(
                int(input("ID equipamento: ")),
                input("Nome: "),
                input("Email: "),
                int(input("Dias: "))
            )

        elif op == "2":
            sistema.devolver(int(input("ID empréstimo: ")))

        elif op == "3":
            sistema.listar_atrasados()

        elif op == "0":
            break

if __name__ == "__main__":
    main()
