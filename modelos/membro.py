from excecoes.erros import PesoInvalidoError, TextoTreinoInvalidoError


class Membro:
    total_membros = 0  # Contador de classe

    def __init__(self, nome, peso, altura, matricula=None):
        self.nome = nome
        self.peso = peso
        self.altura = altura
        if matricula is None:
            Membro.total_membros += 1
            self.__matricula = self.__gerar_matricula()
        else:
            if not isinstance(matricula, str) or not matricula.strip():
                raise ValueError("A matrícula do membro não pode ser vazia.")
            self.__matricula = matricula.strip()
            self._sincronizar_contador(self.__matricula)

    @classmethod
    def _sincronizar_contador(cls, matricula):
        if matricula.startswith("MEM-"):
            parte_num = matricula[4:]
            if parte_num.isdigit():
                numero = int(parte_num)
                if numero > Membro.total_membros:
                    Membro.total_membros = numero

    def __gerar_matricula(self):
        return f"MEM-{Membro.total_membros:03d}"

    @staticmethod
    def classificar_imc(imc):
        if imc < 18.5:
            return "Abaixo do peso"
        if imc < 25.0:
            return "Peso normal"
        if imc < 30.0:
            return "Sobrepeso"
        return "Obesidade"

    @classmethod
    def de_linha(cls, linha):
        """Reconstrói um Membro a partir de uma linha 'matricula;nome;peso;altura'."""
        if not isinstance(linha, str):
            raise TextoTreinoInvalidoError(linha)
        texto = linha.strip()
        partes = [p.strip() for p in texto.split(";")]
        if len(partes) != 4:
            raise TextoTreinoInvalidoError(linha)
        matricula, nome, peso_txt, altura_txt = partes
        try:
            return cls(nome, float(peso_txt), float(altura_txt), matricula=matricula)
        except (ValueError, PesoInvalidoError):
            raise TextoTreinoInvalidoError(linha)

    @property
    def matricula(self):
        return self.__matricula

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        if not isinstance(novo_nome, str) or not novo_nome.strip():
            raise ValueError("O nome do membro não pode ser vazio.")
        self.__nome = novo_nome.strip()

    @property
    def peso(self):
        return self.__peso

    @peso.setter
    def peso(self, novo_peso):
        if novo_peso <= 0:
            raise PesoInvalidoError(novo_peso)
        self.__peso = float(novo_peso)

    @property
    def altura(self):
        return self.__altura

    @altura.setter
    def altura(self, nova_altura):
        if nova_altura <= 0 or nova_altura > 3.0:
            raise ValueError("A altura do membro deve estar entre 0.01 m e 3.00 m.")
        self.__altura = float(nova_altura)

    @property
    def imc(self):
        # Propriedade somente leitura calculada a partir do peso e da altura
        return self.__peso / (self.__altura ** 2)

    def para_linha(self):
        return f"{self.matricula};{self.nome};{self.peso};{self.altura}"

    def descrever(self):
        valor_imc = self.imc
        faixa = Membro.classificar_imc(valor_imc)
        return (
            f"Membro: {self.nome} ({self.matricula}) | Peso: {self.peso:.1f} kg"
            f" | Altura: {self.altura:.2f} m | IMC: {valor_imc:.2f} ({faixa})"
        )

    def __str__(self):
        return f"[{self.matricula}] {self.nome} ({self.peso:.1f} kg, {self.altura:.2f} m)"
