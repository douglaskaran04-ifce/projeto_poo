import os
from excecoes.erros import (
    AcademiaError,
    ExercicioIncompativelError,
    ExercicioNaoEncontradoError,
    MembroNaoEncontradoError,
    TextoTreinoInvalidoError,
)
from modelos.academia import (
    Alongamento,
    Corrida,
    Exercicio,
    Musculacao,
    Natacao,
)
from modelos.interfaces import Cronometravel, Progressivo
from modelos.membro import Membro
from modelos.treino import Treino


class Academia:
    """Classe gerenciadora que centraliza membros, exercícios, treinos e persistência."""

    MAX_EXERCICIOS_POR_TREINO = 6  # Constante de classe (regra de negócio)

    def __init__(self, nome="Academia IFCE Fit"):
        self.__nome = nome
        self.__membros = []
        self.__exercicios = []
        self.__treinos = []

    @property
    def nome(self):
        return self.__nome

    @property
    def membros(self):
        return list(self.__membros)

    @property
    def exercicios(self):
        return list(self.__exercicios)

    @property
    def treinos(self):
        return list(self.__treinos)

    def cadastrar_membro(self, nome, peso, altura):
        membro = Membro(nome, peso, altura)
        self.__membros.append(membro)
        return membro

    def buscar_membro(self, matricula):
        chave = matricula.strip().upper()
        for membro in self.__membros:
            if membro.matricula.upper() == chave:
                return membro
        raise MembroNaoEncontradoError(matricula)

    def cadastrar_exercicio(self, exercicio):
        if not isinstance(exercicio, Exercicio):
            raise ValueError("O objeto informado não é um Exercicio válido.")
        self.__exercicios.append(exercicio)
        return exercicio

    def cadastrar_corrida_texto(self, texto):
        corrida = Corrida.de_texto(texto)
        self.__exercicios.append(corrida)
        return corrida

    def buscar_exercicio(self, codigo):
        chave = codigo.strip().upper()
        for exercicio in self.__exercicios:
            if exercicio.codigo.upper() == chave:
                return exercicio
        raise ExercicioNaoEncontradoError(codigo)

    def buscar_treino(self, matricula, dia_semana):
        membro = self.buscar_membro(matricula)
        dia_alvo = dia_semana.strip().lower()
        for treino in self.__treinos:
            if (
                treino.membro.matricula == membro.matricula
                and treino.dia_semana.lower() == dia_alvo
            ):
                return treino
        return None

    def obter_ou_criar_treino(self, matricula, dia_semana):
        membro = self.buscar_membro(matricula)
        existente = self.buscar_treino(membro.matricula, dia_semana)
        if existente is not None:
            return existente
        novo_treino = Treino(membro, dia_semana)
        self.__treinos.append(novo_treino)
        return novo_treino

    def adicionar_exercicio_ao_treino(self, matricula, dia_semana, codigo_exercicio):
        treino = self.obter_ou_criar_treino(matricula, dia_semana)
        exercicio = self.buscar_exercicio(codigo_exercicio)
        treino.adicionar_exercicio(exercicio, Academia.MAX_EXERCICIOS_POR_TREINO)
        return treino, exercicio

    def listar_treinos_membro(self, matricula):
        membro = self.buscar_membro(matricula)
        return [t for t in self.__treinos if t.membro.matricula == membro.matricula]

    def executar_treino(self, matricula, dia_semana):
        membro = self.buscar_membro(matricula)
        treino = self.buscar_treino(membro.matricula, dia_semana)
        if treino is None:
            raise AcademiaError(
                f"Nenhum treino cadastrado para {membro.nome} em '{dia_semana}'."
            )
        detalhes, total = treino.executar()
        return treino, detalhes, total

    def evoluir_exercicio(self, codigo):
        exercicio = self.buscar_exercicio(codigo)
        if not isinstance(exercicio, Progressivo):
            raise ExercicioIncompativelError(exercicio.nome, "interface Progressivo")
        mensagem = exercicio.evoluir()
        return exercicio, mensagem

    def alterar_carga(self, codigo, nova_carga):
        exercicio = self.buscar_exercicio(codigo)
        if not isinstance(exercicio, Musculacao):
            raise ExercicioIncompativelError(exercicio.nome, "classe Musculacao")
        exercicio.carga = nova_carga
        return exercicio

    def controlar_cronometro(self, codigo, acao):
        exercicio = self.buscar_exercicio(codigo)
        if not isinstance(exercicio, Cronometravel):
            raise ExercicioIncompativelError(exercicio.nome, "interface Cronometravel")
        if acao == "iniciar":
            return exercicio, exercicio.iniciar()
        if acao == "parar":
            return exercicio, exercicio.parar()
        if acao == "tempo":
            return exercicio, exercicio.tempo_decorrido()
        raise ValueError(f"Ação de cronômetro inválida: {acao!r}.")

    def ficha_membro(self, matricula):
        membro = self.buscar_membro(matricula)
        valor_imc = membro.imc
        return {
            "membro": membro,
            "imc": valor_imc,
            "classificacao_imc": Membro.classificar_imc(valor_imc),
            "treinos": self.listar_treinos_membro(membro.matricula),
        }

    def relatorio_calorias_semana(self, matricula):
        membro = self.buscar_membro(matricula)
        treinos = self.listar_treinos_membro(membro.matricula)
        por_dia = []
        total_semana = 0.0
        for treino in treinos:
            calorias_dia = treino.calcular_calorias()
            total_semana += calorias_dia
            por_dia.append((treino.dia_semana, len(treino.exercicios), calorias_dia))
        return membro, por_dia, total_semana

    def carregar_dados_iniciais(self):
        """Popula a academia com dados iniciais quando não há arquivos salvos."""
        membro_padrao = self.cadastrar_membro("Ana Silva", 75.0, 1.72)
        membro_2 = self.cadastrar_membro("Carlos Lima", 82.0, 1.78)

        ex1 = self.cadastrar_exercicio(
            Corrida("Corrida na Esteira", "Pernas / Cardio", 30, 5.0)
        )
        ex2 = self.cadastrar_corrida_texto("Corrida de Rua;Pernas / Cardio;40;8.0")
        ex3 = self.cadastrar_exercicio(Natacao("Nado Crawl", "Corpo Inteiro", 45, 20))
        ex4 = self.cadastrar_exercicio(Musculacao("Supino Reto", "Peitoral", 4, 12, 40.0))
        ex5 = self.cadastrar_exercicio(
            Alongamento("Alongamento Posterior", "Isquiotibiais e Lombar", 120)
        )

        self.adicionar_exercicio_ao_treino(membro_padrao.matricula, "Segunda-feira", ex1.codigo)
        self.adicionar_exercicio_ao_treino(membro_padrao.matricula, "Segunda-feira", ex4.codigo)
        self.adicionar_exercicio_ao_treino(membro_padrao.matricula, "Segunda-feira", ex5.codigo)
        self.adicionar_exercicio_ao_treino(membro_padrao.matricula, "Quarta-feira", ex2.codigo)
        self.adicionar_exercicio_ao_treino(membro_padrao.matricula, "Quarta-feira", ex3.codigo)
        self.adicionar_exercicio_ao_treino(membro_2.matricula, "Terça-feira", ex4.codigo)

    def salvar_dados(self, diretorio="dados"):
        """Salva membros, exercícios e treinos em arquivos .txt usando with open(...)."""
        os.makedirs(diretorio, exist_ok=True)
        arq_membros = os.path.join(diretorio, "membros.txt")
        arq_exercicios = os.path.join(diretorio, "exercicios.txt")
        arq_treinos = os.path.join(diretorio, "treinos.txt")

        with open(arq_membros, "w", encoding="utf-8") as arquivo:
            for membro in self.__membros:
                arquivo.write(membro.para_linha() + "\n")

        with open(arq_exercicios, "w", encoding="utf-8") as arquivo:
            for exercicio in self.__exercicios:
                arquivo.write(exercicio.para_linha() + "\n")

        with open(arq_treinos, "w", encoding="utf-8") as arquivo:
            for treino in self.__treinos:
                arquivo.write(treino.para_linha() + "\n")

        return {
            "membros": len(self.__membros),
            "exercicios": len(self.__exercicios),
            "treinos": len(self.__treinos),
            "diretorio": diretorio,
        }

    def carregar_dados(self, diretorio="dados"):
        """Carrega membros, exercícios e treinos de arquivos .txt, tratando ausência inicial."""
        self.__membros.clear()
        self.__exercicios.clear()
        self.__treinos.clear()

        ausentes = []
        ignoradas = []

        # 1. Carregar membros
        arq_membros = os.path.join(diretorio, "membros.txt")
        try:
            with open(arq_membros, "r", encoding="utf-8") as arquivo:
                for num, linha in enumerate(arquivo, start=1):
                    if not linha.strip():
                        continue
                    try:
                        self.__membros.append(Membro.de_linha(linha))
                    except TextoTreinoInvalidoError as erro:
                        ignoradas.append(f"membros.txt:{num} -> {erro}")
        except FileNotFoundError:
            ausentes.append(arq_membros)

        # 2. Carregar exercícios
        arq_exercicios = os.path.join(diretorio, "exercicios.txt")
        try:
            with open(arq_exercicios, "r", encoding="utf-8") as arquivo:
                for num, linha in enumerate(arquivo, start=1):
                    if not linha.strip():
                        continue
                    try:
                        self.__exercicios.append(Exercicio.de_linha(linha))
                    except TextoTreinoInvalidoError as erro:
                        ignoradas.append(f"exercicios.txt:{num} -> {erro}")
        except FileNotFoundError:
            ausentes.append(arq_exercicios)

        # 3. Carregar treinos
        arq_treinos = os.path.join(diretorio, "treinos.txt")
        try:
            with open(arq_treinos, "r", encoding="utf-8") as arquivo:
                for num, linha in enumerate(arquivo, start=1):
                    conteudo = linha.strip()
                    if not conteudo:
                        continue
                    partes = [p.strip() for p in conteudo.split(";")]
                    if len(partes) != 3:
                        ignoradas.append(f"treinos.txt:{num} -> formato inválido: {conteudo!r}")
                        continue
                    matricula, dia_semana, codigos_txt = partes
                    try:
                        treino = self.obter_ou_criar_treino(matricula, dia_semana)
                        codigos = [c.strip() for c in codigos_txt.split(",") if c.strip()]
                        for codigo in codigos:
                            ex = self.buscar_exercicio(codigo)
                            treino.adicionar_exercicio(ex, Academia.MAX_EXERCICIOS_POR_TREINO)
                    except (AcademiaError, ValueError) as erro:
                        ignoradas.append(f"treinos.txt:{num} -> {erro}")
        except FileNotFoundError:
            ausentes.append(arq_treinos)

        return {
            "membros": len(self.__membros),
            "exercicios": len(self.__exercicios),
            "treinos": len(self.__treinos),
            "ausentes": ausentes,
            "ignoradas": ignoradas,
        }
