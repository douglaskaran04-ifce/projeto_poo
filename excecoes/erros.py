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
    """Levantada quando o peso informado do aluno/membro é menor ou igual a zero."""

    def __init__(self, peso):
        super().__init__(
            f"Peso inválido ({peso} kg). O peso do membro deve ser maior que zero."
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
    """Levantada quando uma linha de texto de exercício/cadastro está mal formada."""

    def __init__(self, texto):
        super().__init__(
            f"Texto de cadastro inválido: {texto!r}."
        )
        self.texto = texto


class TreinoCheioError(AcademiaError):
    """Levantada ao tentar adicionar um exercício além do limite permitido por treino."""

    def __init__(self, dia_semana, limite):
        super().__init__(
            f"Treino de '{dia_semana}' já atingiu o limite máximo de {limite} exercícios."
        )
        self.dia_semana = dia_semana
        self.limite = limite


class MembroNaoEncontradoError(AcademiaError):
    """Levantada quando um membro não é localizado pela matrícula."""

    def __init__(self, matricula):
        super().__init__(
            f"Membro com matrícula '{matricula}' não encontrado na academia."
        )
        self.matricula = matricula


class ExercicioNaoEncontradoError(AcademiaError):
    """Levantada quando um exercício não é localizado pelo código."""

    def __init__(self, codigo):
        super().__init__(
            f"Exercício com código '{codigo}' não encontrado no catálogo."
        )
        self.codigo = codigo


class ExercicioIncompativelError(AcademiaError):
    """Levantada ao tentar aplicar uma operação incompatível com o tipo do exercício."""

    def __init__(self, exercicio, requisito):
        super().__init__(
            f"O exercício '{exercicio}' não suporta esta operação (requer: {requisito})."
        )
        self.exercicio = exercicio
        self.requisito = requisito
