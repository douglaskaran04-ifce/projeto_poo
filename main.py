from erros import (
    AcademiaError,
    CargaInvalidaError,
    CronometroError,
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


def ler_inteiro(mensagem):
    """Lê um número inteiro de forma segura, repetindo até o usuário digitar um valor válido."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError as erro:
            print(f"Entrada inválida: digite um número inteiro válido. (Detalhe: {erro})")
        else:
            return valor


def ler_float(mensagem):
    """Lê um número decimal de forma segura, aceitando ponto ou vírgula."""
    while True:
        try:
            texto = input(mensagem).strip().replace(",", ".")
            valor = float(texto)
        except ValueError as erro:
            print(f"Entrada inválida: digite um número válido. (Detalhe: {erro})")
        else:
            return valor


def criar_ficha_inicial():
    return [
        Corrida("Corrida na Esteira", "Pernas / Cardio", 30, 5.0),
        Corrida.de_texto("Corrida de Rua;Pernas / Cardio;40;8.0"),
        Natacao("Nado Crawl", "Corpo Inteiro", 45, 20),
        Musculacao("Supino Reto", "Peitoral", 4, 12, 40.0),
        Alongamento("Alongamento Posterior", "Isquiotibiais e Lombar", 120),
    ]


def listar_exercicios(treino):
    print("\n=== FICHA DE TREINO ATUAL ===")
    for indice, exercicio in enumerate(treino, start=1):
        print(f"{indice}. {exercicio}")
        print(f"   {exercicio.descrever()}")
    print(f"Total na ficha: {len(treino)} | Instâncias criadas: {Exercicio.total_exercicios}")


def calcular_calorias_ficha(treino):
    print("\n=== CÁLCULO DE GASTO CALÓRICO ===")
    peso = ler_float("Informe o peso do aluno (kg): ")
    total_calorias = 0.0

    try:
        for exercicio in treino:
            calorias = exercicio.calcular_calorias(peso)
            total_calorias += calorias
            print(f"  {exercicio.codigo} - {exercicio.nome}: {calorias:.2f} kcal")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"Gasto calórico total estimado para {peso:.1f} kg: {total_calorias:.2f} kcal")
    finally:
        print("Consulta de gasto calórico finalizada.")


def cadastrar_corrida_texto(treino):
    print("\n=== CADASTRAR CORRIDA POR TEXTO ===")
    print("Formato esperado: nome;grupo_muscular;duracao_min;distancia_km")
    print("Exemplo: Tiro 100m;Pernas;15;2.5")
    texto = input("Digite os dados da corrida: ")

    try:
        nova_corrida = Corrida.de_texto(texto)
    except TextoTreinoInvalidoError as erro:
        print(f"[Cadastro recusado] {erro}")
        print(f"  Texto recebido: {erro.texto!r}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        treino.append(nova_corrida)
        print("Corrida cadastrada com sucesso!")
        print(f"  {nova_corrida.descrever()}")
    finally:
        print(f"Exercícios na ficha: {len(treino)} (Total cadastrados: {Exercicio.total_exercicios})")


def selecionar_exercicio(treino, filtro=None, descricao_filtro="exercício"):
    elegiveis = [
        ex for ex in treino if filtro is None or isinstance(ex, filtro)
    ]
    if not elegiveis:
        print(f"Nenhum {descricao_filtro} disponível na ficha.")
        return None

    for indice, exercicio in enumerate(elegiveis, start=1):
        print(f"{indice}. {exercicio}")

    escolha = ler_inteiro(f"Escolha o número do {descricao_filtro}: ")
    if not 1 <= escolha <= len(elegiveis):
        print(f"Opção inválida: escolha um número entre 1 e {len(elegiveis)}.")
        return None
    return elegiveis[escolha - 1]


def alterar_carga_musculacao(treino):
    print("\n=== ALTERAR CARGA (MUSCULAÇÃO) ===")
    exercicio = selecionar_exercicio(treino, Musculacao, "exercício de musculação")
    if exercicio is None:
        return

    nova_carga = ler_float(
        f"Nova carga para {exercicio.nome} (0 a {Musculacao.CARGA_MAXIMA_SEGURANCA:.1f} kg): "
    )
    try:
        exercicio.carga = nova_carga
    except CargaInvalidaError as erro:
        print(f"[Carga recusada] {erro}")
        print(
            f"  Solicitado: {erro.valor:.1f} kg | "
            f"Limite máximo: {erro.maximo:.1f} kg"
        )
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"Carga atualizada com sucesso! Novo volume total: {exercicio.volume_total:.1f} kg")
    finally:
        print(f"Estado atual: {exercicio}")


def evoluir_exercicio(treino):
    print("\n=== EVOLUIR EXERCÍCIO (PROGRESSIVO) ===")
    exercicio = selecionar_exercicio(treino, Progressivo, "exercício progressivo")
    if exercicio is None:
        return

    try:
        mensagem = exercicio.evoluir()
    except CargaInvalidaError as erro:
        print(f"[Progressão bloqueada] {erro}")
        print(
            f"  Carga resultante ({erro.valor:.1f} kg) ultrapassa o máximo "
            f"de {erro.maximo:.1f} kg."
        )
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"[Progressão] {mensagem}")
    finally:
        print(f"Estado atual: {exercicio}")


def controlar_cronometro(treino):
    print("\n=== CONTROLAR CRONÔMETRO (CRONOMETRÁVEL) ===")
    exercicio = selecionar_exercicio(treino, Cronometravel, "exercício cronometrável")
    if exercicio is None:
        return

    print("1. Iniciar cronômetro")
    print("2. Parar cronômetro")
    print("3. Ver tempo registrado")
    acao = ler_inteiro("Escolha a ação: ")

    try:
        if acao == 1:
            resultado = exercicio.iniciar()
        elif acao == 2:
            resultado = exercicio.parar()
        elif acao == 3:
            resultado = exercicio.tempo_decorrido()
        else:
            print("Ação inválida. Escolha 1, 2 ou 3.")
            return
    except CronometroError as erro:
        print(f"[Cronômetro] {erro}")
        print(f"  Exercício: {erro.exercicio} | Estado atual: {erro.estado}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"[Cronômetro] {resultado}")
    finally:
        status = "em andamento" if exercicio.em_andamento else "parado"
        print(f"Situação do cronômetro de {exercicio.nome}: {status}.")


def demonstrar_partes_anteriores(treino):
    print("\n=== DEMONSTRAÇÃO DAS PARTES 1, 2 E 3 ===")
    print("1) Teste de classe abstrata Exercicio:")
    try:
        Exercicio("Exercício Genérico", "Corpo Todo")
    except TypeError as erro:
        print(f"   Erro esperado: {erro}")

    print("\n2) Verificações de contratos (interfaces) e utilitários de classe:")
    print(f"   {treino[0].nome} é Cronometravel? {isinstance(treino[0], Cronometravel)}")
    print(f"   {treino[3].nome} é Progressivo? {isinstance(treino[3], Progressivo)}")
    print(f"   {treino[4].nome} é Progressivo? {isinstance(treino[4], Progressivo)}")
    print(f"   Texto 'Agachamento' é válido? {Exercicio.texto_valido('Agachamento')}")
    print(f"   Carga máxima permitida na musculação: {Musculacao.CARGA_MAXIMA_SEGURANCA} kg")
    print(f"   Total de exercícios criados: {Exercicio.total_exercicios}")


def exibir_menu():
    print("\n" + "=" * 56)
    print("  SISTEMA DE GESTÃO DE TREINOS — ACADEMIA (PARTE 4)")
    print("=" * 56)
    print("1. Listar ficha de treino")
    print("2. Calcular gasto calórico da ficha")
    print("3. Cadastrar corrida a partir de texto (de_texto)")
    print("4. Alterar carga de musculação")
    print("5. Evoluir exercício (Progressivo)")
    print("6. Controlar cronômetro (Cronometravel)")
    print("7. Demonstrar recursos das Partes 1, 2 e 3")
    print("0. Sair")
    print("=" * 56)


def main():
    treino = criar_ficha_inicial()
    print("Sistema de Gestão de Treinos iniciado com 5 exercícios padrão.")

    while True:
        exibir_menu()
        try:
            opcao = ler_inteiro("Escolha uma opção: ")

            if opcao == 1:
                listar_exercicios(treino)
            elif opcao == 2:
                calcular_calorias_ficha(treino)
            elif opcao == 3:
                cadastrar_corrida_texto(treino)
            elif opcao == 4:
                alterar_carga_musculacao(treino)
            elif opcao == 5:
                evoluir_exercicio(treino)
            elif opcao == 6:
                controlar_cronometro(treino)
            elif opcao == 7:
                demonstrar_partes_anteriores(treino)
            elif opcao == 0:
                print("Encerrando o Sistema de Gestão de Treinos. Até logo!")
                break
            else:
                print("Opção inexistente. Escolha um número entre 0 e 7.")
        except AcademiaError as erro:
            print(f"[Erro inesperado de domínio] {erro}")
        except ValueError as erro:
            print(f"[Erro de validação] {erro}")
        except (KeyboardInterrupt, EOFError):
            print("\nEncerramento solicitado pelo usuário.")
            break


if __name__ == "__main__":
    main()
