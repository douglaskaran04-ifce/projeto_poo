from modelos.academia import Exercicio, Corrida, Musculacao

supino = Musculacao("Supino Reto", "Peitoral", 4, 12, 40.0)
corrida = Corrida("Corrida Leve", "Pernas", 30, 5.0)

# Descomente UMA linha por vez para capturar o Traceback no terminal:

# Tentativa 1: Atribuir valor inválido a uma propriedade com validação (CargaInvalidaError)
#supino.carga = -15.0

# Tentativa 2: Tentar escrever em propriedade somente leitura (AttributeError)
#supino.codigo = "EX-999"

# Tentativa 3: Tentar acessar diretamente um atributo privado (AttributeError)
#print(corrida.__distancia)

# Tentativa 4: Chamar um método privado de fora da classe (AttributeError)
#supino.__gerar_codigo()