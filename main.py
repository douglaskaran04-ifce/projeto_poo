from modelos.academia import (
    Exercicio,
    Aerobico,
    Corrida,
    Natacao,
    Musculacao,
    Alongamento,
)
from modelos.interfaces import Cronometravel, Progressivo

# 1. Teste de erro ao tentar instanciar a classe abstrata Exercicio
print("=== TESTE DE CLASSE ABSTRATA ===")
try:
    exercicio_generico = Exercicio("Exercício Genérico", "Corpo Todo")
except TypeError as erro:
    print(f"Erro esperado: {erro}\n")

peso_aluno = 75.0  # Peso de referência em kg para o cálculo de calorias

# Lista contendo objetos de todas as classes folha (incluindo fábrica @classmethod)
treino_do_dia = [
    Corrida("Corrida na Esteira", "Pernas / Cardio", 30, 5.0),
    Corrida.de_texto("Corrida de Rua;Pernas / Cardio;40;8.0"),
    Natacao("Nado Crawl", "Corpo Inteiro", 45, 20),
    Musculacao("Supino Reto", "Peitoral", 4, 12, 40.0),
    Alongamento("Alongamento Posterior", "Isquiotibiais e Lombar", 120),
]

print(f"=== FICHA DE TREINO (Aluno: {peso_aluno} kg) ===")
print(f"Total de exercícios cadastrados: {Exercicio.total_exercicios}\n")

for exercicio in treino_do_dia:
    print(exercicio)
    print(exercicio.descrever())
    print(f"Gasto estimado: {exercicio.calcular_calorias(peso_aluno):.2f} kcal")

    if isinstance(exercicio, Cronometravel):
        print(f"  [Cronômetro] {exercicio.iniciar()} -> {exercicio.tempo_decorrido()}")

    if isinstance(exercicio, Progressivo):
        print(f"  [Progressão] {exercicio.evoluir()}")

    print("-" * 60)

# Verificações explícitas com isinstance() e utilitários de classe
print("Verificações de contrato e recursos de classe:")
print(f"Corrida é Cronometravel? {isinstance(treino_do_dia[0], Cronometravel)}")
print(f"Musculacao é Progressivo? {isinstance(treino_do_dia[3], Progressivo)}")
print(f"Alongamento é Progressivo? {isinstance(treino_do_dia[4], Progressivo)}")
print(f"Texto 'Agachamento' é válido? {Exercicio.texto_valido('Agachamento')}")
print(f"Carga máxima permitida na musculação: {Musculacao.CARGA_MAXIMA_SEGURANCA} kg")