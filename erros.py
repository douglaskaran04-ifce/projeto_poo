class AcademiaError(Exception):
    """Exceção base de todas as regras de domínio do sistema de academia."""


class CargaInvalidaError(AcademiaError):
    """Levantada quando uma carga está fora do limite seguro de musculação."""

    def __init__(self, valor, maximo):
        super().__init__(
            f"Carga de {valor:.1f} kg fora do limite permitido (0.0 kg a {maximo:.1f} kg)."
        )
        self.valor = valor
        self.maximo = maximo


class PesoInvalidoError(AcademiaError):
    """Levantada quando o peso informado do aluno é menor ou igual a zero."""

    def __init__(self, peso):
        super().__init__(
            f"Peso inválido ({peso} kg). O peso do aluno deve ser maior que zero."
        )
        self.peso = peso


class CronometroError(AcademiaError):
    """Levantada ao tentar iniciar um cronômetro ativo ou parar um já parado."""

    def __init__(self, exercicio, estado):
        super().__init__(
            f"Operação inválida no cronômetro de '{exercicio}': o cronômetro já está {estado}."
        )
        self.exercicio = exercicio
        self.estado = estado


class TextoTreinoInvalidoError(AcademiaError):
    """Levantada quando o texto de cadastro de corrida está fora do formato esperado."""

    def __init__(self, texto):
        super().__init__(
            f"Texto de cadastro inválido: {texto!r}. "
            "Use o formato 'nome;grupo_muscular;duracao;distancia'."
        )
        self.texto = texto
