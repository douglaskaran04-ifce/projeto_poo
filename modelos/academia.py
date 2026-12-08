from abc import ABC, abstractmethod
from excecoes.erros import (
    CargaInvalidaError,
    CronometroError,
    PesoInvalidoError,
    TextoTreinoInvalidoError,
)
from modelos.interfaces import Cronometravel, Progressivo


class Exercicio(ABC):
    total_exercicios = 0  # Contador de classe

    def __init__(self, nome, grupo_muscular, codigo=None):
        self.nome = nome
        self.grupo_muscular = grupo_muscular
        if codigo is None:
            Exercicio.total_exercicios += 1
            self.__codigo = self.__gerar_codigo()
        else:
            if not Exercicio.texto_valido(codigo):
                raise ValueError("O código do exercício não pode ser vazio.")
            self.__codigo = codigo.strip()
            self._sincronizar_contador(self.__codigo)

    @classmethod
    def _sincronizar_contador(cls, codigo):
        if codigo.startswith("EX-"):
            parte_num = codigo[3:]
            if parte_num.isdigit():
                numero = int(parte_num)
                if numero > Exercicio.total_exercicios:
                    Exercicio.total_exercicios = numero

    @staticmethod
    def texto_valido(texto):
        return isinstance(texto, str) and len(texto.strip()) > 0

    @classmethod
    def de_linha(cls, linha):
        """Fábrica polimórfica que reconstrói um exercício a partir de uma linha de arquivo."""
        if not isinstance(linha, str):
            raise TextoTreinoInvalidoError(linha)
        texto_limpo = linha.strip()
        if not texto_limpo:
            raise TextoTreinoInvalidoError(linha)

        partes = [p.strip() for p in texto_limpo.split(";")]
        tipo = partes[0].upper()

        try:
            if tipo == "CORRIDA" and len(partes) == 6:
                _, codigo, nome, grupo, duracao, distancia = partes
                return Corrida(nome, grupo, int(duracao), float(distancia), codigo=codigo)
            if tipo == "NATACAO" and len(partes) == 6:
                _, codigo, nome, grupo, duracao, piscinas = partes
                return Natacao(nome, grupo, int(duracao), int(piscinas), codigo=codigo)
            if tipo == "MUSCULACAO" and len(partes) == 7:
                _, codigo, nome, grupo, series, repeticoes, carga = partes
                return Musculacao(
                    nome,
                    grupo,
                    int(series),
                    int(repeticoes),
                    float(carga),
                    codigo=codigo,
                )
            if tipo == "ALONGAMENTO" and len(partes) == 5:
                _, codigo, nome, grupo, duracao_segundos = partes
                return Alongamento(nome, grupo, int(duracao_segundos), codigo=codigo)
            if tipo == "AEROBICO" and len(partes) == 5:
                _, codigo, nome, grupo, duracao = partes
                return Aerobico(nome, grupo, int(duracao), codigo=codigo)
        except (ValueError, CargaInvalidaError):
            raise TextoTreinoInvalidoError(linha)

        raise TextoTreinoInvalidoError(linha)

    def __gerar_codigo(self):
        return f"EX-{Exercicio.total_exercicios:03d}"

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        if not Exercicio.texto_valido(novo_nome):
            raise ValueError("O nome do exercício não pode ser vazio.")
        self.__nome = novo_nome.strip()

    @property
    def grupo_muscular(self):
        return self.__grupo_muscular

    @grupo_muscular.setter
    def grupo_muscular(self, novo_grupo):
        if not Exercicio.texto_valido(novo_grupo):
            raise ValueError("O grupo muscular não pode ser vazio.")
        self.__grupo_muscular = novo_grupo.strip()

    @abstractmethod
    def calcular_calorias(self, peso):
        pass

    def _validar_peso(self, peso):
        if peso <= 0:
            raise PesoInvalidoError(peso)

    @abstractmethod
    def descrever(self):
        pass

    @abstractmethod
    def para_linha(self):
        pass

    def __str__(self):
        return f"[{self.codigo}] {self.nome} ({self.grupo_muscular})"


class Aerobico(Exercicio, Cronometravel, Progressivo):
    def __init__(self, nome, grupo_muscular, duracao, codigo=None):
        super().__init__(nome, grupo_muscular, codigo=codigo)
        self.duracao = duracao  # Passa pelo setter
        self.__em_andamento = False

    @property
    def em_andamento(self):
        return self.__em_andamento

    @property
    def duracao(self):
        return self._duracao

    @duracao.setter
    def duracao(self, nova_duracao):
        if nova_duracao <= 0:
            raise ValueError("A duração do exercício aeróbico deve ser maior que zero.")
        self._duracao = nova_duracao

    def calcular_calorias(self, peso):
        self._validar_peso(peso)
        return (peso * 0.5) + (self._duracao * peso * 0.08)

    def descrever(self):
        return (
            f"Exercício: {self.nome} | Grupo muscular: {self.grupo_muscular}"
            f" | Duração: {self.duracao} min"
        )

    def para_linha(self):
        return f"AEROBICO;{self.codigo};{self.nome};{self.grupo_muscular};{self.duracao}"

    def iniciar(self):
        if self.__em_andamento:
            raise CronometroError(self.nome, "em andamento")
        self.__em_andamento = True
        return f"Cronômetro iniciado para {self.nome}."

    def parar(self):
        if not self.__em_andamento:
            raise CronometroError(self.nome, "parado")
        self.__em_andamento = False
        return f"Cronômetro pausado em {self.nome}."

    def tempo_decorrido(self):
        return f"Tempo registrado: {self.duracao} minutos."

    def evoluir(self):
        self.duracao += 5
        return f"Evolução em {self.nome}: duração aumentada para {self.duracao} min."

    def __str__(self):
        return super().__str__() + f" - {self.duracao} min"


class Corrida(Aerobico):
    def __init__(self, nome, grupo_muscular, duracao, distancia, codigo=None):
        super().__init__(nome, grupo_muscular, duracao, codigo=codigo)
        self.distancia = distancia  # distância em km

    @classmethod
    def de_texto(cls, texto):
        if not isinstance(texto, str):
            raise TextoTreinoInvalidoError(texto)
        partes = texto.split(";")
        if len(partes) != 4:
            raise TextoTreinoInvalidoError(texto)
        nome, grupo, duracao, distancia = partes
        try:
            duracao_int = int(duracao)
            distancia_float = float(distancia)
            if duracao_int <= 0 or distancia_float <= 0:
                raise ValueError("Duração e distância devem ser positivas.")
            return cls(nome.strip(), grupo.strip(), duracao_int, distancia_float)
        except ValueError:
            raise TextoTreinoInvalidoError(texto)

    @property
    def distancia(self):
        return self.__distancia

    @distancia.setter
    def distancia(self, nova_distancia):
        if nova_distancia <= 0:
            raise ValueError("A distância da corrida deve ser maior que zero.")
        self.__distancia = nova_distancia

    @property
    def ritmo_medio(self):
        # Propriedade calculada: pace médio em min/km
        return self._duracao / self.__distancia

    def calcular_calorias(self, peso):
        return super().calcular_calorias(peso) + (self.__distancia * peso * 0.5)

    def descrever(self):
        return (
            super().descrever()
            + f" | Distância: {self.distancia:.1f} km | Pace: {self.ritmo_medio:.2f} min/km"
        )

    def para_linha(self):
        return (
            f"CORRIDA;{self.codigo};{self.nome};{self.grupo_muscular};"
            f"{self.duracao};{self.distancia}"
        )

    def evoluir(self):
        self.distancia += 0.5
        return f"Evolução em {self.nome}: distância aumentada para {self.distancia:.1f} km."

    def __str__(self):
        return super().__str__() + f" ({self.distancia:.1f} km)"


class Natacao(Aerobico):
    def __init__(self, nome, grupo_muscular, duracao, piscinas, codigo=None):
        super().__init__(nome, grupo_muscular, duracao, codigo=codigo)
        self.piscinas = piscinas

    @property
    def piscinas(self):
        return self.__piscinas

    @piscinas.setter
    def piscinas(self, novas_piscinas):
        if novas_piscinas <= 0:
            raise ValueError("A quantidade de piscinas deve ser maior que zero.")
        self.__piscinas = novas_piscinas

    def calcular_calorias(self, peso):
        return super().calcular_calorias(peso) + (self.__piscinas * 6.5)

    def descrever(self):
        return super().descrever() + f" | Piscinas: {self.piscinas}"

    def para_linha(self):
        return (
            f"NATACAO;{self.codigo};{self.nome};{self.grupo_muscular};"
            f"{self.duracao};{self.piscinas}"
        )

    def evoluir(self):
        self.piscinas += 2
        return f"Evolução em {self.nome}: meta aumentada para {self.piscinas} piscinas."


class Musculacao(Exercicio, Progressivo):
    CARGA_MAXIMA_SEGURANCA = 300.0  # Constante de classe (kg)

    def __init__(self, nome, grupo_muscular, series, repeticoes, carga, codigo=None):
        super().__init__(nome, grupo_muscular, codigo=codigo)
        self.series = series
        self.repeticoes = repeticoes
        self.carga = carga

    @property
    def series(self):
        return self.__series

    @series.setter
    def series(self, novas_series):
        if novas_series <= 0:
            raise ValueError("O número de séries deve ser maior que zero.")
        self.__series = novas_series

    @property
    def repeticoes(self):
        return self.__repeticoes

    @repeticoes.setter
    def repeticoes(self, novas_repeticoes):
        if novas_repeticoes <= 0:
            raise ValueError("O número de repetições deve ser maior que zero.")
        self.__repeticoes = novas_repeticoes

    @property
    def carga(self):
        return self.__carga

    @carga.setter
    def carga(self, nova_carga):
        if not 0 <= nova_carga <= Musculacao.CARGA_MAXIMA_SEGURANCA:
            raise CargaInvalidaError(nova_carga, Musculacao.CARGA_MAXIMA_SEGURANCA)
        self.__carga = nova_carga

    @property
    def volume_total(self):
        # Propriedade calculada: tonelagem total levantada no exercício
        return self.__series * self.__repeticoes * self.__carga

    def calcular_calorias(self, peso):
        self._validar_peso(peso)
        gasto_volume = self.volume_total * 0.1
        return (peso * 0.5) + gasto_volume

    def descrever(self):
        return (
            f"Exercício: {self.nome} | Grupo muscular: {self.grupo_muscular}"
            f" | Treino: {self.series}x{self.repeticoes} com {self.carga:.1f} kg"
            f" (Volume: {self.volume_total:.1f} kg)"
        )

    def para_linha(self):
        return (
            f"MUSCULACAO;{self.codigo};{self.nome};{self.grupo_muscular};"
            f"{self.series};{self.repeticoes};{self.carga}"
        )

    def evoluir(self):
        nova_carga = self.carga + 2.0
        if nova_carga > Musculacao.CARGA_MAXIMA_SEGURANCA:
            raise CargaInvalidaError(nova_carga, Musculacao.CARGA_MAXIMA_SEGURANCA)
        self.carga = nova_carga
        return f"Evolução em {self.nome}: carga aumentada para {self.carga:.1f} kg."

    def __str__(self):
        return super().__str__() + f" [{self.series}x{self.repeticoes} - {self.carga:.1f}kg]"


class Alongamento(Exercicio):
    def __init__(self, nome, grupo_muscular, duracao_segundos, codigo=None):
        super().__init__(nome, grupo_muscular, codigo=codigo)
        self.duracao_segundos = duracao_segundos

    @property
    def duracao_segundos(self):
        return self.__duracao_segundos

    @duracao_segundos.setter
    def duracao_segundos(self, nova_duracao):
        if nova_duracao <= 0:
            raise ValueError("A duração do alongamento em segundos deve ser maior que zero.")
        self.__duracao_segundos = nova_duracao

    def calcular_calorias(self, peso):
        self._validar_peso(peso)
        return (peso * 0.5) + (self.__duracao_segundos * 0.05)

    def descrever(self):
        return (
            f"Exercício: {self.nome} | Grupo muscular: {self.grupo_muscular}"
            f" | Tempo: {self.duracao_segundos}s"
        )

    def para_linha(self):
        return (
            f"ALONGAMENTO;{self.codigo};{self.nome};{self.grupo_muscular};"
            f"{self.duracao_segundos}"
        )

    def __str__(self):
        return super().__str__() + f" - {self.duracao_segundos}s"
