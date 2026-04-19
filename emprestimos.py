import datetime

class Sistema:
    def __init__(self):
        self.equipamentos = [
            {"id": 1, "nome": "Notebook Dell",  "tipo": "notebook", "disponivel": True},
            {"id": 2, "nome": "Projetor Epson", "tipo": "projetor", "disponivel": True},
            {"id": 3, "nome": "Cabo HDMI",      "tipo": "cabo",      "disponivel": True},
        ]
        self.emprestimos = []

        self.taxa_multa = {
            "notebook": 10.0,
            "projetor": 15.0,
            "cabo": 2.0
        }

    def buscar_equipamento(self, equipamento_id):
        for e in self.equipamentos:
            if e["id"] == equipamento_id:
                return e
        return None

    def calcular_multa(self, tipo, dias_atraso):
        if dias_atraso <= 0:
            return 0
        return dias_atraso * self.taxa_multa.get(tipo, 0)

    def enviar_email(self, email, mensagem):
        print(f"[EMAIL] {email} — {mensagem}")

    def registrar(self, equipamento_id, usuario_nome, usuario_email, dias):
        equipamento = self.buscar_equipamento(equipamento_id)

        if not equipamento or not equipamento["disponivel"]:
            print("Equipamento inválido ou indisponível")
            return False

        hoje = datetime.date.today()
        devolucao = hoje + datetime.timedelta(days=dias)

        emprestimo = {
            "id": len(self.emprestimos) + 1,
            "equipamento": equipamento,
            "usuario_nome": usuario_nome,
            "usuario_email": usuario_email,
            "data_devolucao": devolucao,
            "devolvido": False
        }

        self.emprestimos.append(emprestimo)
        equipamento["disponivel"] = False

        self.enviar_email(usuario_email, f"Empréstimo até {devolucao}")
        return True

    def devolver(self, emprestimo_id):
        emprestimo = next((e for e in self.emprestimos if e["id"] == emprestimo_id), None)

        if not emprestimo or emprestimo["devolvido"]:
            print("Empréstimo inválido ou já devolvido")
            return

        hoje = datetime.date.today()
        atraso = (hoje - emprestimo["data_devolucao"]).days

        multa = self.calcular_multa(
            emprestimo["equipamento"]["tipo"], atraso
        )

        emprestimo["devolvido"] = True
        emprestimo["equipamento"]["disponivel"] = True

        self.enviar_email(emprestimo["usuario_email"], f"Multa: R${multa:.2f}")
        print(f"Devolução registrada. Multa: R${multa:.2f}")

    def listar_atrasados(self):
        hoje = datetime.date.today()

        for e in self.emprestimos:
            if not e["devolvido"] and e["data_devolucao"] < hoje:
                atraso = (hoje - e["data_devolucao"]).days
                multa = self.calcular_multa(e["equipamento"]["tipo"], atraso)

                print(f"{e['usuario_nome']} — {atraso} dias — R${multa:.2f}")
                self.enviar_email(e["usuario_email"], "Você está em atraso!")
