from excecoes.erros import (
    AcademiaError,
    CargaInvalidaError,
    CronometroError,
    ExercicioIncompativelError,
    ExercicioNaoEncontradoError,
    MembroNaoEncontradoError,
    PesoInvalidoError,
    TextoTreinoInvalidoError,
    TreinoCheioError,
)
from modelos.academia import (
    Alongamento,
    Corrida,
    Exercicio,
    Musculacao,
    Natacao,
)
from modelos.gerenciador import Academia
from modelos.interfaces import Cronometravel, Progressivo
from modelos.membro import Membro

DIRETORIO_DADOS = "dados"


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


def inicializar_academia():
    academia = Academia()
    resultado = academia.carregar_dados(DIRETORIO_DADOS)

    if resultado["ausentes"]:
        print("Aviso de inicialização: arquivos de dados não encontrados na primeira execução:")
        for caminho in resultado["ausentes"]:
            print(f"  - {caminho}")

    if resultado["ignoradas"]:
        print("Linhas inválidas ignoradas durante o carregamento:")
        for aviso in resultado["ignoradas"]:
            print(f"  - {aviso}")

    if resultado["membros"] == 0 and resultado["exercicios"] == 0:
        academia.carregar_dados_iniciais()
        print("Dados iniciais padrão carregados em memória (2 membros, 5 exercícios, 3 treinos).")
    else:
        print(
            f"Dados carregados de '{DIRETORIO_DADOS}/': "
            f"{resultado['membros']} membro(s), "
            f"{resultado['exercicios']} exercício(s), "
            f"{resultado['treinos']} treino(s)."
        )

    return academia


def exibir_membros_resumo(academia):
    print("\nMembros cadastrados:")
    if not academia.membros:
        print("  (Nenhum membro cadastrado)")
        return
    for membro in academia.membros:
        print(f"  {membro}")


def exibir_exercicios_resumo(academia):
    print("\nExercícios no catálogo:")
    if not academia.exercicios:
        print("  (Nenhum exercício cadastrado)")
        return
    for exercicio in academia.exercicios:
        print(f"  {exercicio}")


def opcao_cadastrar_membro(academia):
    print("\n=== CADASTRAR MEMBRO ===")
    nome = input("Nome do membro: ")
    peso = ler_float("Peso (kg): ")
    altura = ler_float("Altura (m, ex.: 1.75): ")

    try:
        membro = academia.cadastrar_membro(nome, peso, altura)
    except PesoInvalidoError as erro:
        print(f"[Peso recusado] {erro} (Valor informado: {erro.peso} kg)")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    except ValueError as erro:
        print(f"[Dados inválidos] {erro}")
    else:
        print("Membro cadastrado com sucesso!")
        print(f"  {membro.descrever()}")
    finally:
        print(f"Total de membros na academia: {len(academia.membros)}")


def opcao_cadastrar_exercicio(academia):
    print("\n=== CADASTRAR EXERCÍCIO ===")
    print("1. Corrida (formulário)")
    print("2. Corrida por texto (Corrida.de_texto)")
    print("3. Natação")
    print("4. Musculação")
    print("5. Alongamento")
    tipo = ler_inteiro("Escolha o tipo de exercício: ")

    try:
        if tipo == 1:
            nome = input("Nome da corrida: ")
            grupo = input("Grupo muscular: ")
            duracao = ler_inteiro("Duração (min): ")
            distancia = ler_float("Distância (km): ")
            exercicio = academia.cadastrar_exercicio(Corrida(nome, grupo, duracao, distancia))
        elif tipo == 2:
            print("Formato: nome;grupo_muscular;duracao_min;distancia_km")
            print("Exemplo: Tiro 100m;Pernas;15;2.5")
            texto = input("Digite os dados da corrida: ")
            exercicio = academia.cadastrar_corrida_texto(texto)
        elif tipo == 3:
            nome = input("Nome da natação: ")
            grupo = input("Grupo muscular: ")
            duracao = ler_inteiro("Duração (min): ")
            piscinas = ler_inteiro("Quantidade de piscinas: ")
            exercicio = academia.cadastrar_exercicio(Natacao(nome, grupo, duracao, piscinas))
        elif tipo == 4:
            nome = input("Nome do exercício de musculação: ")
            grupo = input("Grupo muscular: ")
            series = ler_inteiro("Séries: ")
            repeticoes = ler_inteiro("Repetições: ")
            carga = ler_float(f"Carga em kg (0 a {Musculacao.CARGA_MAXIMA_SEGURANCA:.1f}): ")
            exercicio = academia.cadastrar_exercicio(
                Musculacao(nome, grupo, series, repeticoes, carga)
            )
        elif tipo == 5:
            nome = input("Nome do alongamento: ")
            grupo = input("Grupo muscular: ")
            segundos = ler_inteiro("Duração (segundos): ")
            exercicio = academia.cadastrar_exercicio(Alongamento(nome, grupo, segundos))
        else:
            print("Tipo de exercício inválido. Escolha uma opção de 1 a 5.")
            return
    except TextoTreinoInvalidoError as erro:
        print(f"[Cadastro recusado] {erro}")
        print(f"  Texto recebido: {erro.texto!r}")
    except CargaInvalidaError as erro:
        print(f"[Carga recusada] {erro}")
        print(f"  Solicitado: {erro.valor:.1f} kg | Limite máximo: {erro.maximo:.1f} kg")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    except ValueError as erro:
        print(f"[Dados inválidos] {erro}")
    else:
        print("Exercício cadastrado com sucesso!")
        print(f"  {exercicio}")
        print(f"  {exercicio.descrever()}")
    finally:
        print(
            f"Catálogo atual: {len(academia.exercicios)} exercício(s) "
            f"(Total criado: {Exercicio.total_exercicios})"
        )


def opcao_montar_treino(academia):
    print("\n=== MONTAR TREINO (ADICIONAR EXERCÍCIO) ===")
    exibir_membros_resumo(academia)
    matricula = input("Matrícula do membro (ex.: MEM-001): ").strip()
    dia_semana = input("Dia da semana (ex.: Segunda-feira): ").strip()
    exibir_exercicios_resumo(academia)
    codigo = input("Código do exercício (ex.: EX-001): ").strip()

    try:
        treino, exercicio = academia.adicionar_exercicio_ao_treino(
            matricula, dia_semana, codigo
        )
    except TreinoCheioError as erro:
        print(f"[Treino cheio] {erro}")
        print(f"  Dia: {erro.dia_semana} | Limite máximo: {erro.limite} exercícios")
    except MembroNaoEncontradoError as erro:
        print(f"[Membro não encontrado] {erro}")
    except ExercicioNaoEncontradoError as erro:
        print(f"[Exercício não encontrado] {erro}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    except ValueError as erro:
        print(f"[Dados inválidos] {erro}")
    else:
        print(f"Exercício '{exercicio.nome}' adicionado ao treino de {treino.dia_semana}!")
        print(f"  {treino.descrever()}")
    finally:
        print(f"Limite máximo por treino: {Academia.MAX_EXERCICIOS_POR_TREINO} exercício(s).")


def opcao_executar_treino(academia):
    print("\n=== EXECUTAR TREINO (GASTO CALÓRICO POLIMÓRFICO) ===")
    exibir_membros_resumo(academia)
    matricula = input("Matrícula do membro (ex.: MEM-001): ").strip()

    try:
        treinos = academia.listar_treinos_membro(matricula)
        if not treinos:
            print("Este membro ainda não possui treinos cadastrados.")
            return
        print("Treinos disponíveis para o membro:")
        for treino in treinos:
            print(f"  - {treino.descrever()}")

        dia_semana = input("Informe o dia da semana para executar: ").strip()
        treino, detalhes, total_kcal = academia.executar_treino(matricula, dia_semana)
    except MembroNaoEncontradoError as erro:
        print(f"[Membro não encontrado] {erro}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"\nExecutando {treino.dia_semana} para {treino.membro.nome} ({treino.membro.peso:.1f} kg):")
        for exercicio, calorias in detalhes:
            print(f"  {exercicio.codigo} - {exercicio.nome}: {calorias:.2f} kcal")
            print(f"     {exercicio.descrever()}")
        print(f"Gasto calórico total do treino: {total_kcal:.2f} kcal")
    finally:
        print("Execução de treino finalizada.")


def opcao_evoluir_ou_alterar_carga(academia):
    print("\n=== EVOLUIR EXERCÍCIO / ALTERAR CARGA ===")
    print("1. Evoluir exercício (interface Progressivo)")
    print("2. Alterar carga de musculação (Musculacao)")
    sub = ler_inteiro("Escolha a operação: ")
    if sub not in (1, 2):
        print("Opção inválida. Escolha 1 ou 2.")
        return

    exibir_exercicios_resumo(academia)
    codigo = input("Código do exercício (ex.: EX-004): ").strip()

    try:
        if sub == 1:
            exercicio, mensagem = academia.evoluir_exercicio(codigo)
        else:
            nova_carga = ler_float(
                f"Nova carga em kg (0 a {Musculacao.CARGA_MAXIMA_SEGURANCA:.1f}): "
            )
            exercicio = academia.alterar_carga(codigo, nova_carga)
            mensagem = (
                f"Carga atualizada para {exercicio.carga:.1f} kg! "
                f"Novo volume total: {exercicio.volume_total:.1f} kg."
            )
    except CargaInvalidaError as erro:
        print(f"[Carga recusada] {erro}")
        print(f"  Solicitado: {erro.valor:.1f} kg | Limite máximo: {erro.maximo:.1f} kg")
    except ExercicioIncompativelError as erro:
        print(f"[Operação incompatível] {erro}")
        print(f"  Exercício: {erro.exercicio} | Requisito: {erro.requisito}")
    except ExercicioNaoEncontradoError as erro:
        print(f"[Exercício não encontrado] {erro}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"[Sucesso] {mensagem}")
        print(f"  Estado atualizado: {exercicio}")
    finally:
        print("Operação de progressão/carga encerrada.")


def opcao_controlar_cronometro(academia):
    print("\n=== CONTROLAR CRONÔMETRO (INTERFACE CRONOMETRAVEL) ===")
    exibir_exercicios_resumo(academia)
    codigo = input("Código do exercício (ex.: EX-001): ").strip()

    print("1. Iniciar cronômetro")
    print("2. Parar cronômetro")
    print("3. Ver tempo registrado")
    escolha = ler_inteiro("Escolha a ação: ")
    mapa_acoes = {1: "iniciar", 2: "parar", 3: "tempo"}
    if escolha not in mapa_acoes:
        print("Ação inválida. Escolha 1, 2 ou 3.")
        return

    exercicio = None
    try:
        exercicio, resultado = academia.controlar_cronometro(codigo, mapa_acoes[escolha])
    except CronometroError as erro:
        print(f"[Cronômetro] {erro}")
        print(f"  Exercício: {erro.exercicio} | Estado atual: {erro.estado}")
    except ExercicioIncompativelError as erro:
        print(f"[Operação incompatível] {erro}")
        print(f"  Exercício: {erro.exercicio} | Requisito: {erro.requisito}")
    except ExercicioNaoEncontradoError as erro:
        print(f"[Exercício não encontrado] {erro}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"[Cronômetro] {resultado}")
    finally:
        if exercicio is not None:
            status = "em andamento" if exercicio.em_andamento else "parado"
            print(f"Situação atual do cronômetro de {exercicio.nome}: {status}.")
        else:
            print("Consulta de cronômetro finalizada.")


def opcao_ver_ficha_membro(academia):
    print("\n=== FICHA DO MEMBRO (COM IMC) ===")
    exibir_membros_resumo(academia)
    matricula = input("Matrícula do membro (ex.: MEM-001): ").strip()

    try:
        ficha = academia.ficha_membro(matricula)
    except MembroNaoEncontradoError as erro:
        print(f"[Membro não encontrado] {erro}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        membro = ficha["membro"]
        print(f"\n{membro.descrever()}")
        print(f"IMC calculado: {ficha['imc']:.2f} — Classificação: {ficha['classificacao_imc']}")
        if not ficha["treinos"]:
            print("Treinos cadastrados: nenhum.")
        else:
            print("Treinos cadastrados:")
            for treino in ficha["treinos"]:
                print(f"  * {treino.descrever()}")
                for ex in treino.exercicios:
                    print(f"      - {ex}")


def opcao_relatorio_calorias_semana(academia):
    print("\n=== RELATÓRIO DE CALORIAS DA SEMANA ===")
    exibir_membros_resumo(academia)
    matricula = input("Matrícula do membro (ex.: MEM-001): ").strip()

    try:
        membro, por_dia, total_semana = academia.relatorio_calorias_semana(matricula)
    except MembroNaoEncontradoError as erro:
        print(f"[Membro não encontrado] {erro}")
    except AcademiaError as erro:
        print(f"[Erro da Academia - {type(erro).__name__}] {erro}")
    else:
        print(f"\nRelatório semanal — {membro.nome} ({membro.matricula})")
        if not por_dia:
            print("  Nenhum treino cadastrado na semana.")
        else:
            for dia, qtd_ex, kcal in por_dia:
                print(f"  - {dia}: {qtd_ex} exercício(s) -> {kcal:.2f} kcal")
            print(f"Total semanal estimado: {total_semana:.2f} kcal")


def opcao_listar_e_demonstrar_poo(academia):
    print("\n=== CATÁLOGO COMPLETO E DEMONSTRAÇÃO DE POO ===")
    exibir_membros_resumo(academia)
    print("\nDetalhes dos exercícios (polimorfismo com descrever()):")
    for exercicio in academia.exercicios:
        print(f"  {exercicio}")
        print(f"     {exercicio.descrever()}")

    print("\nTreinos registrados:")
    if not academia.treinos:
        print("  (Nenhum treino cadastrado)")
    for treino in academia.treinos:
        print(f"  {treino.descrever()}")

    print("\n--- Verificações de POO (Partes 1 a 4) ---")
    print("1) Tentativa de instanciar classe abstrata Exercicio:")
    try:
        Exercicio("Genérico", "Corpo Todo")
    except TypeError as erro:
        print(f"   Erro esperado: {erro}")

    print("2) Contratos de interfaces (isinstance) e recursos de classe:")
    for ex in academia.exercicios[:5]:
        print(
            f"   {ex.codigo} ({type(ex).__name__}): "
            f"Cronometravel={isinstance(ex, Cronometravel)} | "
            f"Progressivo={isinstance(ex, Progressivo)}"
        )
    print(f"   Exercicio.texto_valido('Agachamento') = {Exercicio.texto_valido('Agachamento')}")
    print(f"   Membro.classificar_imc(24.0) = {Membro.classificar_imc(24.0)}")
    print(f"   Musculacao.CARGA_MAXIMA_SEGURANCA = {Musculacao.CARGA_MAXIMA_SEGURANCA} kg")
    print(f"   Academia.MAX_EXERCICIOS_POR_TREINO = {Academia.MAX_EXERCICIOS_POR_TREINO}")
    print(f"   Exercicio.total_exercicios = {Exercicio.total_exercicios}")


def opcao_salvar_dados(academia):
    print("\n=== SALVAR DADOS EM ARQUIVO ===")
    try:
        resumo = academia.salvar_dados(DIRETORIO_DADOS)
    except OSError as erro:
        print(f"[Erro ao salvar arquivos] {erro}")
    else:
        print(
            f"Dados salvos com sucesso em '{resumo['diretorio']}/': "
            f"{resumo['membros']} membro(s), "
            f"{resumo['exercicios']} exercício(s), "
            f"{resumo['treinos']} treino(s)."
        )


def exibir_menu(nome_academia):
    print("\n" + "=" * 60)
    print(f"  {nome_academia.upper()} — SISTEMA DE GESTÃO DE TREINOS")
    print("=" * 60)
    print(" 1. Cadastrar membro")
    print(" 2. Cadastrar exercício")
    print(" 3. Montar treino (adicionar exercício ao dia)")
    print(" 4. Executar treino (calcular calorias)")
    print(" 5. Evoluir exercício / Alterar carga")
    print(" 6. Controlar cronômetro (Cronometravel)")
    print(" 7. Ver ficha do membro (com IMC)")
    print(" 8. Relatório de calorias da semana")
    print(" 9. Listar catálogo completo e demonstrar POO")
    print("10. Salvar dados em arquivo")
    print(" 0. Salvar e sair")
    print("=" * 60)


def main():
    academia = inicializar_academia()

    while True:
        exibir_menu(academia.nome)
        try:
            opcao = ler_inteiro("Escolha uma opção: ")

            if opcao == 1:
                opcao_cadastrar_membro(academia)
            elif opcao == 2:
                opcao_cadastrar_exercicio(academia)
            elif opcao == 3:
                opcao_montar_treino(academia)
            elif opcao == 4:
                opcao_executar_treino(academia)
            elif opcao == 5:
                opcao_evoluir_ou_alterar_carga(academia)
            elif opcao == 6:
                opcao_controlar_cronometro(academia)
            elif opcao == 7:
                opcao_ver_ficha_membro(academia)
            elif opcao == 8:
                opcao_relatorio_calorias_semana(academia)
            elif opcao == 9:
                opcao_listar_e_demonstrar_poo(academia)
            elif opcao == 10:
                opcao_salvar_dados(academia)
            elif opcao == 0:
                opcao_salvar_dados(academia)
                print("Encerrando o Sistema de Gestão de Treinos. Até logo!")
                break
            else:
                print("Opção inexistente. Escolha um número entre 0 e 10.")
        except AcademiaError as erro:
            print(f"[Erro de domínio - {type(erro).__name__}] {erro}")
        except ValueError as erro:
            print(f"[Erro de validação] {erro}")
        except (KeyboardInterrupt, EOFError):
            print("\nEncerramento solicitado pelo usuário.")
            break


if __name__ == "__main__":
    main()
