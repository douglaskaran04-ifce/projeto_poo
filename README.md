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