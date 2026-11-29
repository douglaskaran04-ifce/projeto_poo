```mermaid
classDiagram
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
        -__gerar_codigo() str
        +calcular_calorias(peso)* float
        +descrever()* str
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
        +int duracao
        +calcular_calorias(peso) float
        +descrever() str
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
        +evoluir() str
        +__str__() str
    }

    class Natacao {
        -int __piscinas
        +int piscinas
        +calcular_calorias(peso) float
        +descrever() str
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
        +evoluir() str
        +__str__() str
    }

    class Alongamento {
        -int __duracao_segundos
        +int duracao_segundos
        +calcular_calorias(peso) float
        +descrever() str
        +__str__() str
    }

    Exercicio <|-- Aerobico
    Exercicio <|-- Musculacao
    Exercicio <|-- Alongamento
    Aerobico <|-- Corrida
    Aerobico <|-- Natacao

    Cronometravel <|.. Aerobico
    Progressivo <|.. Aerobico
    Progressivo <|.. Musculacao
```