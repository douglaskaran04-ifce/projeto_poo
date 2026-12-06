# Sistema de Gestão de Treinos — Tema: Academia

**Objetivo do sistema:** Gerenciar rotinas de treinos e calcular de forma polimórfica o gasto calórico e o detalhamento de exercícios aeróbicos, de musculação e de alongamento.

## Integrantes da Equipe
- Douglas Karan
- Carlos Jefferson
- Fernando Carvalho

## Documentação e Modelagem
- [Diagrama de Classes (Mermaid)](docs/diagrama.md)

## Parte 2 — Classes Abstratas e Interfaces

Nesta etapa, aplicamos os conceitos de abstração e contratos utilizando o módulo `abc` do Python:

- **Classe Abstrata (`Exercicio`):** Herda de `ABC` e impede que um exercício genérico seja instanciado diretamente. Possui os métodos abstratos `calcular_calorias(peso)` e `descrever()`, além do método concreto `__str__()`, que é reaproveitado por toda a hierarquia.
- **Interfaces (`modelos/interfaces.py`):**
  - **`Cronometravel`:** Define os métodos `iniciar()`, `parar()` e `tempo_decorrido()`. É implementada pela classe `Aerobico` (e herdada por `Corrida` e `Natacao`).
  - **`Progressivo`:** Define o método `evoluir()` para progressão de treino (tempo, distância, piscinas ou carga). É implementada por `Aerobico` (`Corrida` e `Natacao`) e `Musculacao`.
- **Classe sem interfaces (`Alongamento`):** Herda apenas de `Exercicio`, demonstrando que interfaces representam capacidades específicas e não pertencem obrigatoriamente a toda a família de classes.

---

# Parte 3: Encapsulamento

## Equipe

- Tema: Sistema de Gestão de Treinos (Academia)
- Integrantes: Douglas Karan, Carlos Jefferson, Fernando Carvalho

## 1. Decisões de encapsulamento

| Classe | Atributo | Visibilidade (`_` ou `__`) | Justificativa |
|---|---|---|---|
| `Exercicio` | `__codigo` | privado (`__`) | Identificador único gerado automaticamente; não pode ser alterado externamente. |
| `Exercicio` | `__nome` | privado (`__`) | Deve passar pela validação do setter para impedir nomes vazios ou apenas espaços. |
| `Exercicio` | `__grupo_muscular` | privado (`__`) | Deve passar pela validação do setter para impedir strings vazias. |
| `Aerobico` | `_duracao` | protegido (`_`) | Precisa ser validado pelo setter (`> 0`), mas também acessado diretamente pela subclasse `Corrida` no cálculo do ritmo médio. |
| `Corrida` | `__distancia` | privado (`__`) | Impede atribuição direta de distâncias negativas ou nulas fora da classe. |
| `Natacao` | `__piscinas` | privado (`__`) | Impede atribuição direta de quantidade de piscinas inválida (`<= 0`). |
| `Musculacao` | `__series` | privado (`__`) | Garante que o número de séries seja sempre maior que zero via setter. |
| `Musculacao` | `__repeticoes` | privado (`__`) | Garante que o número de repetições seja sempre maior que zero via setter. |
| `Musculacao` | `__carga` | privado (`__`) | Impede cargas negativas ou acima do limite de segurança (`CARGA_MAXIMA_SEGURANCA`). |
| `Alongamento` | `__duracao_segundos` | privado (`__`) | Garante tempo de alongamento sempre positivo via setter. |

## 2. Propriedades (`@property`)

| Classe | Propriedade | Tipo (validação, somente leitura ou calculada) | Regra aplicada |
|---|---|---|---|
| `Exercicio` | `codigo` | somente leitura | Gerado internamente por `__gerar_codigo()` com base em `total_exercicios`; não possui setter. |
| `Exercicio` | `nome` | validação | Deve ser uma string não vazia (`Exercicio.texto_valido()`). |
| `Exercicio` | `grupo_muscular` | validação | Deve ser uma string não vazia (`Exercicio.texto_valido()`). |
| `Aerobico` | `duracao` | validação | Deve ser maior que zero (`nova_duracao > 0`). |
| `Corrida` | `distancia` | validação | Deve ser maior que zero (`nova_distancia > 0`). |
| `Corrida` | `ritmo_medio` | calculada | Calcula na hora o pace médio em min/km (`self._duracao / self.__distancia`). |
| `Natacao` | `piscinas` | validação | Deve ser maior que zero (`novas_piscinas > 0`). |
| `Musculacao` | `series` | validação | Deve ser maior que zero (`novas_series > 0`). |
| `Musculacao` | `repeticoes` | validação | Deve ser maior que zero (`novas_repeticoes > 0`). |
| `Musculacao` | `carga` | validação | Deve estar entre `0` e `Musculacao.CARGA_MAXIMA_SEGURANCA` (`300.0 kg`). |
| `Musculacao` | `volume_total` | calculada | Calcula na hora a tonelagem levantada (`series * repeticoes * carga`). |
| `Alongamento` | `duracao_segundos` | validação | Deve ser maior que zero (`nova_duracao > 0`). |

## 3. Atributos e métodos de classe

| Classe | Elemento | Tipo (constante, contador, `@classmethod` ou `@staticmethod`) | Para que serve |
|---|---|---|---|
| `Musculacao` | `CARGA_MAXIMA_SEGURANCA` | constante (`300.0`) | Define o limite máximo de carga permitido (300 kg) na validação do setter `carga`. |
| `Exercicio` | `total_exercicios` | contador | Contabiliza o total de exercícios instanciados e alimenta a geração sequencial de códigos (`EX-001`, `EX-002`...). |
| `Corrida` | `de_texto(texto)` | `@classmethod` | Método fábrica que cria uma instância de `Corrida` a partir de uma string delimitada por ponto e vírgula (`"nome;grupo;duracao;distancia"`). |
| `Exercicio` | `texto_valido(texto)` | `@staticmethod` | Valida se um texto não é vazio; utilizado dentro dos setters `nome` e `grupo_muscular`. |

## 4. Métodos privados ou protegidos

| Classe | Método | O que faz | Quem o chama |
|---|---|---|---|
| `Exercicio` | `__gerar_codigo()` | Formata o código identificador sequencial (`EX-001`, `EX-002`, etc.) a partir de `Exercicio.total_exercicios`. | `Exercicio.__init__()` |

## 5. Testes de proteção

| Tentativa | Erro esperado | Mensagem exibida no terminal |
|---|---|---|
| `supino.carga = -15.0` | `ValueError` | `ValueError: Carga inválida. Deve estar entre 0 e 300.0 kg.` |
| `supino.codigo = "EX-999"` | `AttributeError` | `AttributeError: property 'codigo' of 'Musculacao' object has no setter` |
| `print(corrida.__distancia)` | `AttributeError` | `AttributeError: 'Corrida' object has no attribute '__distancia'. Did you mean: 'distancia'?` |
| `supino.__gerar_codigo()` | `AttributeError` | `AttributeError: 'Musculacao' object has no attribute '__gerar_codigo'` |

## 6. Diagrama de classes atualizado

- [Diagrama de Classes - Parte 3 (Mermaid)](docs/diagrama.md)

## 7. Como executar

```bash
python main.py
```

O programa executa a validação da classe abstrata `Exercicio`, exibe o total de exercícios cadastrados pelo contador de classe, instancia objetos das classes `Corrida` (incluindo via fábrica `de_texto`), `Natacao`, `Musculacao` e `Alongamento`, calcula o gasto calórico e as propriedades calculadas (`ritmo_medio` e `volume_total`) e valida os contratos das interfaces `Cronometravel` e `Progressivo`.

Para executar os testes de proteção individualmente (descomentando um caso por vez):

```bash
python testes_protecao.py
```

## 8. Divisão de tarefas na Parte 3

| Integrante | O que fez nesta parte |
|---|---|
| Douglas Karan | Refatoração de `Exercicio` e `Aerobico`, implementação de `total_exercicios`, `__gerar_codigo()`, `texto_valido()`, `main.py` e `testes_protecao.py`. |
| Carlos Jefferson | Refatoração de `Corrida` e `Natacao`, implementação da fábrica `Corrida.de_texto()`, propriedade calculada `ritmo_medio` e diagrama UML. |
| Fernando Carvalho | Refatoração de `Musculacao` e `Alongamento`, implementação de `CARGA_MAXIMA_SEGURANCA`, propriedade calculada `volume_total` e documentação no `README.md`. |

---

# Parte 4: Tratamento de Exceções

## Equipe

- Tema: Sistema de Gestão de Treinos (Academia)
- Integrantes: Douglas Karan, Carlos Jefferson, Fernando Carvalho

## 1. Hierarquia de exceções

| Exceção | Herda de | Dados que carrega | Regra de domínio que representa |
|---|---|---|---|
| `AcademiaError` | `Exception` | nenhum | Erro base de todas as regras de domínio do sistema de academia. |
| `CargaInvalidaError` | `AcademiaError` | `valor`, `maximo` | Impede definir ou evoluir a carga da musculação fora do intervalo seguro (`0.0 kg` a `300.0 kg`). |
| `PesoInvalidoError` | `AcademiaError` | `peso` | Impede calcular o gasto calórico com peso do aluno menor ou igual a zero. |
| `CronometroError` | `AcademiaError` | `exercicio`, `estado` | Impede iniciar um cronômetro que já está em andamento ou parar um cronômetro que já está parado. |
| `TextoTreinoInvalidoError` | `AcademiaError` | `texto` | Traduz erros de formato, conversão ou valores inválidos ao cadastrar uma corrida via `Corrida.de_texto()`. |

## 2. Onde as exceções são levantadas (`raise`)

| Classe | Método | Exceção levantada | Quando |
|---|---|---|---|
| `Exercicio` | `_validar_peso(peso)` (chamado em `calcular_calorias()`) | `PesoInvalidoError` | Quando o peso informado do aluno é `<= 0`. |
| `Aerobico` | `iniciar()` | `CronometroError` | Quando se tenta iniciar o cronômetro de um exercício que já está em andamento. |
| `Aerobico` | `parar()` | `CronometroError` | Quando se tenta parar o cronômetro de um exercício que já está parado. |
| `Corrida` | `de_texto(texto)` | `TextoTreinoInvalidoError` | Quando a string não tem 4 campos separados por `;` ou possui valores inválidos para conversão/validação. |
| `Musculacao` | `evoluir()` | `CargaInvalidaError` | Quando a progressão de `+2.0 kg` ultrapassa `Musculacao.CARGA_MAXIMA_SEGURANCA` (`300.0 kg`). |
| `Musculacao` | `carga` (setter) | `CargaInvalidaError` | Quando a carga atribuída é menor que `0` ou maior que `Musculacao.CARGA_MAXIMA_SEGURANCA` (`300.0 kg`). |

## 3. Onde as exceções são tratadas (`try/except`)

| Arquivo | Trecho (operação) | Exceções capturadas | O que o programa faz | Usa `else` ou `finally`? |
|---|---|---|---|---|
| `main.py` | `ler_inteiro()` e `ler_float()` (leitura segura do menu) | `ValueError` | Avisa que a entrada é inválida e repete a pergunta em laço até receber um número válido. | `else`: retorna o valor convertido com sucesso. |
| `main.py` | `calcular_calorias_ficha()` | `AcademiaError` (exceção base) | Captura `PesoInvalidoError` pela base, exibe o nome da classe do erro e a mensagem ao usuário. | `else`: exibe o total geral de calorias; `finally`: informa o fim da consulta. |
| `main.py` | `cadastrar_corrida_texto()` | `TextoTreinoInvalidoError`, `AcademiaError` | Informa que o cadastro foi recusado, exibe o texto recebido (`erro.texto`) e volta ao menu. | `else`: adiciona a corrida na ficha e exibe sua descrição; `finally`: mostra o total de exercícios. |
| `main.py` | `alterar_carga_musculacao()` | `CargaInvalidaError`, `AcademiaError` | Mostra a mensagem de carga recusada com os valores `erro.valor` e `erro.maximo` e mantém a carga anterior. | `else`: confirma a atualização e o novo volume total; `finally`: exibe o estado atual do exercício. |
| `main.py` | `evoluir_exercicio()` | `CargaInvalidaError`, `AcademiaError` | Bloqueia a progressão acima de `300.0 kg`, exibe a carga resultante (`erro.valor`) e o limite (`erro.maximo`). | `else`: mostra a mensagem de evolução; `finally`: exibe o estado atual do exercício. |
| `main.py` | `controlar_cronometro()` | `CronometroError`, `AcademiaError` | Exibe o aviso de operação inválida com `erro.exercicio` e `erro.estado` sem interromper o programa. | `else`: exibe a ação realizada no cronômetro; `finally`: mostra a situação atual (`em andamento` ou `parado`). |
| `main.py` | `main()` (laço do menu) | `AcademiaError`, `ValueError`, `(KeyboardInterrupt, EOFError)` | Garante que qualquer erro de domínio ou validação cancele apenas a operação atual e retorne ao menu; encerra com limpeza ao receber interrupção. | não |

## 4. Testes de erro

| Situação testada | Resultado esperado | Mensagem exibida no terminal |
|---|---|---|
| Digitar texto (`abc`) onde se espera número no menu | `ValueError` tratado em `ler_inteiro()` e nova solicitação | `Entrada inválida: digite um número inteiro válido. (Detalhe: invalid literal for int() with base 10: 'abc')` |
| Dois erros seguidos no menu: cadastrar corrida com texto mal formado (`CorridaInvalida;abc`) e logo após alterar carga do Supino Reto para `350` | `TextoTreinoInvalidoError` e `CargaInvalidaError` tratados em sequência; programa continua no menu | `[Cadastro recusado] Texto de cadastro inválido: 'CorridaInvalida;abc'. Use o formato 'nome;grupo_muscular;duracao;distancia'.` seguido de `[Carga recusada] Carga de 350.0 kg fora do limite permitido (0.0 kg a 300.0 kg). Solicitado: 350.0 kg \| Limite máximo: 300.0 kg` |
| Calcular gasto calórico com peso inválido (`-70`) disparando o `except` da exceção base (`AcademiaError`) | `PesoInvalidoError` capturada por `except AcademiaError as erro` e execução do `finally` | `[Erro da Academia - PesoInvalidoError] Peso inválido (-70.0 kg). O peso do aluno deve ser maior que zero.` / `Consulta de gasto calórico finalizada.` |
| Tentar parar o cronômetro de `Corrida na Esteira` antes de iniciar | `CronometroError` tratado com dados (`exercicio` e `estado`) e execução do `finally` | `[Cronômetro] Operação inválida no cronômetro de 'Corrida na Esteira': o cronômetro já está parado.` / `Situação do cronômetro de Corrida na Esteira: parado.` |
| Evoluir `Supino Reto` já com `300.0 kg` (violando `CARGA_MAXIMA_SEGURANCA` no método `evoluir()`) | `CargaInvalidaError` tratada com carga resultante e limite máximo | `[Progressão bloqueada] Carga de 302.0 kg fora do limite permitido (0.0 kg a 300.0 kg). Carga resultante (302.0 kg) ultrapassa o máximo de 300.0 kg.` |
| Cadastrar corrida válida por texto (`Tiro 100m;Pernas;15;2.5`) passando pelo `else` e `finally` | Fluxo normal adiciona a corrida na ficha (`else`) e atualiza o contador exibido (`finally`) | `Corrida cadastrada com sucesso! Exercício: Tiro 100m \| Grupo muscular: Pernas \| Duração: 15 min \| Distância: 2.5 km \| Pace: 6.00 min/km` / `Exercícios na ficha: 6 (Total cadastrados: 6)` |

## 5. Diagrama de classes atualizado

- [Diagrama de Classes - Parte 4 (Mermaid)](docs/diagrama.md)

## 6. Como executar

```bash
python main.py
```

Ao executar, o programa inicializa a ficha padrão com 5 exercícios (cobrindo `Corrida`, `Corrida.de_texto`, `Natacao`, `Musculacao` e `Alongamento`) e exibe um menu interativo no terminal com leitura segura (`ler_inteiro` e `ler_float`). O usuário pode listar a ficha, calcular o gasto calórico, cadastrar corridas via texto, alterar cargas de musculação, evoluir exercícios progressivos, controlar o cronômetro de exercícios aeróbicos e executar a demonstração das Partes 1, 2 e 3 — tudo com tratamento completo de exceções para que nenhuma entrada inválida ou violação de regra derrube o programa.

## 7. Divisão de tarefas na Parte 4

| Integrante | O que fez nesta parte |
|---|---|
| Douglas Karan | Criação do módulo `erros.py` com a hierarquia de exceções (`AcademiaError` e filhas), implementação das funções de leitura segura (`ler_inteiro` e `ler_float`) e refatoração do menu interativo em `main.py`. |
| Carlos Jefferson | Integração das exceções em `Exercicio`, `Aerobico` (`iniciar`/`parar` com `CronometroError`) e `Corrida.de_texto()` (`TextoTreinoInvalidoError`), além da atualização do diagrama UML em `docs/diagrama.md`. |
| Fernando Carvalho | Integração de `CargaInvalidaError` em `Musculacao` (setter `carga` e método `evoluir()`), execução dos testes de erro no terminal e documentação da Parte 4 no `README.md`. |