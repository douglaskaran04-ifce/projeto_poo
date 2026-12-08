from excecoes.erros import TreinoCheioError
from modelos.academia import Exercicio


class Treino:
    """Classe de registro que associa um membro, um dia da semana e seus exercícios."""

    def __init__(self, membro, dia_semana, exercicios=None):
        self.__membro = membro
        self.dia_semana = dia_semana
        self.__exercicios = []
        if exercicios:
            for exercicio in exercicios:
                self.__exercicios.append(exercicio)

    @property
    def membro(self):
        return self.__membro

    @property
    def dia_semana(self):
        return self.__dia_semana

    @dia_semana.setter
    def dia_semana(self, novo_dia):
        if not isinstance(novo_dia, str) or not novo_dia.strip():
            raise ValueError("O dia da semana do treino não pode ser vazio.")
        self.__dia_semana = novo_dia.strip()

    @property
    def exercicios(self):
        # Retorna uma cópia para proteger a coleção interna
        return list(self.__exercicios)

    def adicionar_exercicio(self, exercicio, limite):
        if not isinstance(exercicio, Exercicio):
            raise ValueError("O item adicionado ao treino deve ser um Exercicio válido.")
        if len(self.__exercicios) >= limite:
            raise TreinoCheioError(self.__dia_semana, limite)
        self.__exercicios.append(exercicio)

    def executar(self):
        """Calcula polimorficamente as calorias de todos os exercícios do treino."""
        detalhes = []
        total_calorias = 0.0
        for exercicio in self.__exercicios:
            calorias = exercicio.calcular_calorias(self.__membro.peso)
            total_calorias += calorias
            detalhes.append((exercicio, calorias))
        return detalhes, total_calorias

    def calcular_calorias(self):
        _, total = self.executar()
        return total

    def para_linha(self):
        codigos = ",".join(ex.codigo for ex in self.__exercicios)
        return f"{self.__membro.matricula};{self.__dia_semana};{codigos}"

    def descrever(self):
        qtd = len(self.__exercicios)
        total = self.calcular_calorias() if qtd > 0 else 0.0
        return (
            f"Treino de {self.__dia_semana} — {self.__membro.nome} ({self.__membro.matricula})"
            f" | {qtd} exercício(s) | Estimativa: {total:.2f} kcal"
        )

    def __str__(self):
        return (
            f"{self.__dia_semana} ({self.__membro.matricula}) - "
            f"{len(self.__exercicios)} exercício(s)"
        )
