```mermaid
classDiagram
    class Exception

    class AcademiaError {
        <<exception>>
    }

    class CargaInvalidaError {
        <<exception>>
        +float valor
        +float maximo
    }

    class PesoInvalidoError {
        <<exception>>
        +float peso
    }

    class CronometroError {
        <<exception>>
        +str exercicio
        +str estado
    }

    class TextoTreinoInvalidoError {
        <<exception>>
        +str texto
    }

    class TreinoCheioError {
        <<exception>>
        +str dia_semana
        +int limite
    }

    class MembroNaoEncontradoError {
        <<exception>>
        +str matricula
    }

    class ExercicioNaoEncontradoError {
        <<exception>>
        +str codigo
    }

    class ExercicioIncompativelError {
        <<exception>>
        +str exercicio
        +str requisito
    }

    class Exercicio {
        <<abstract>>
        +int total_exercicios$
        -str __codigo
        -str __nome
        -str __grupo_muscular
        +str codigo
        +str nome
        +str grupo_muscular
        +texto_valido(texto)$ bool
        +de_linha(linha)$ Exercicio
        -__gerar_codigo() str
        #_validar_peso(peso)
        +calcular_calorias(peso)* float
        +descrever()* str
        +para_linha()* str
        +__str__() str
    }

    class Cronometravel {
        <<interface>>
        +iniciar() str
        +parar() str
        +tempo_decorrido() str
    }

    class Progressivo {
        <<interface>>
        +evoluir() str
    }

    class Aerobico {
        #int _duracao
        -bool __em_andamento
        +int duracao
        +bool em_andamento
        +calcular_calorias(peso) float
        +descrever() str
        +para_linha() str
        +iniciar() str
        +parar() str
        +tempo_decorrido() str
        +evoluir() str
        +__str__() str
    }

    class Corrida {
        -float __distancia
        +float distancia
        +float ritmo_medio
        +de_texto(texto)$ Corrida
        +calcular_calorias(peso) float
        +descrever() str
        +para_linha() str
        +evoluir() str
        +__str__() str
    }

    class Natacao {
        -int __piscinas
        +int piscinas
        +calcular_calorias(peso) float
        +descrever() str
        +para_linha() str
        +evoluir() str
    }

    class Musculacao {
        +float CARGA_MAXIMA_SEGURANCA$
        -int __series
        -int __repeticoes
        -float __carga
        +int series
        +int repeticoes
        +float carga
        +float volume_total
        +calcular_calorias(peso) float
        +descrever() str
        +para_linha() str
        +evoluir() str
        +__str__() str
    }

    class Alongamento {
        -int __duracao_segundos
        +int duracao_segundos
        +calcular_calorias(peso) float
        +descrever() str
        +para_linha() str
        +__str__() str
    }

    class Membro {
        +int total_membros$
        -str __matricula
        -str __nome
        -float __peso
        -float __altura
        +str matricula
        +str nome
        +float peso
        +float altura
        +float imc
        +classificar_imc(imc)$ str
        +de_linha(linha)$ Membro
        -__gerar_matricula() str
        +para_linha() str
        +descrever() str
        +__str__() str
    }

    class Treino {
        -Membro __membro
        -str __dia_semana
        -list __exercicios
        +Membro membro
        +str dia_semana
        +list exercicios
        +adicionar_exercicio(exercicio, limite)
        +executar() tuple
        +calcular_calorias() float
        +para_linha() str
        +descrever() str
        +__str__() str
    }

    class Academia {
        +int MAX_EXERCICIOS_POR_TREINO$
        -str __nome
        -list __membros
        -list __exercicios
        -list __treinos
        +str nome
        +list membros
        +list exercicios
        +list treinos
        +cadastrar_membro(nome, peso, altura) Membro
        +buscar_membro(matricula) Membro
        +cadastrar_exercicio(exercicio) Exercicio
        +cadastrar_corrida_texto(texto) Corrida
        +buscar_exercicio(codigo) Exercicio
        +adicionar_exercicio_ao_treino(matricula, dia_semana, codigo) tuple
        +executar_treino(matricula, dia_semana) tuple
        +evoluir_exercicio(codigo) tuple
        +alterar_carga(codigo, nova_carga) Musculacao
        +controlar_cronometro(codigo, acao) tuple
        +ficha_membro(matricula) dict
        +relatorio_calorias_semana(matricula) tuple
        +salvar_dados(diretorio) dict
        +carregar_dados(diretorio) dict
    }

    Exception <|-- AcademiaError
    AcademiaError <|-- CargaInvalidaError
    AcademiaError <|-- PesoInvalidoError
    AcademiaError <|-- CronometroError
    AcademiaError <|-- TextoTreinoInvalidoError
    AcademiaError <|-- TreinoCheioError
    AcademiaError <|-- MembroNaoEncontradoError
    AcademiaError <|-- ExercicioNaoEncontradoError
    AcademiaError <|-- ExercicioIncompativelError

    Exercicio <|-- Aerobico
    Exercicio <|-- Musculacao
    Exercicio <|-- Alongamento
    Aerobico <|-- Corrida
    Aerobico <|-- Natacao

    Cronometravel <|.. Aerobico
    Progressivo <|.. Aerobico
    Progressivo <|.. Musculacao

    Academia o-- Membro
    Academia o-- Exercicio
    Academia o-- Treino
    Treino --> Membro
    Treino o-- Exercicio

    Exercicio ..> PesoInvalidoError : raises
    Exercicio ..> TextoTreinoInvalidoError : raises
    Aerobico ..> CronometroError : raises
    Corrida ..> TextoTreinoInvalidoError : raises
    Musculacao ..> CargaInvalidaError : raises
    Membro ..> PesoInvalidoError : raises
    Membro ..> TextoTreinoInvalidoError : raises
    Treino ..> TreinoCheioError : raises
    Academia ..> MembroNaoEncontradoError : raises
    Academia ..> ExercicioNaoEncontradoError : raises
    Academia ..> ExercicioIncompativelError : raises
```
