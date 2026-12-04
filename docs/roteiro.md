# Roteiro de estudo

O fio condutor é uma pergunta: **quais ordens de execução são permitidas e quais delas produzem o mesmo resultado?** A comutatividade responde quando a ordem não importa. A ordem parcial descreve quais ordens são permitidas. As intercalações mostram o que acontece quando ninguém controla a ordem. A coordenação impõe uma ordem, e isso custa caro. As últimas notas voltam ao começo: quando as operações comutam, são associativas e idempotentes, as réplicas convergem sem coordenação.

Cada nota tem um código em [`code/`](../code/) que reproduz os exemplos e as tabelas de conferência. As leituras de cada etapa estão em [referencias.md](referencias.md).

| # | Nota | Matemática | Computação | Código |
| --- | --- | --- | --- | --- |
| 01 | [Comutatividade](01-comutatividade.md) | composição e associatividade, quantificadores (provar × refutar), translações, teorema por indução, contagem por bijeção | ordem altera o estado | verificar se duas operações comutam e enumerar as ordens permitidas |
| 02 | [Dependências como setas](02-dependencias.md) | ordem parcial, elemento minimal, contagem de extensões lineares, altura e largura (Mirsky, Dilworth), funções afins | ordenação topológica, escalonamento de tarefas | algoritmo de Kahn, recorrência de $e(P)$, critério de comutação afim |
| 03 | [Intercalações e atomicidade](03-intercalacoes.md) | passos como funções sobre o estado, condições de Bernstein, caminhos em grade, $\binom{m+n}{m}$ e Stirling | `x = x + 1` vira ler, calcular e escrever; atualização perdida | conferência do lema de Bernstein e enumeração de todas as intercalações |
| 04 | Independência e traços | monoide de traços (palavras módulo comutação) | intercalações equivalentes, redução de ordem parcial | agrupar intercalações em classes de equivalência |
| 05 | Exclusão mútua | invariantes; *safety* e *liveness* | Peterson, padaria de Lamport, semáforos | verificar Peterson por busca exaustiva de estados |
| 06 | Deadlock | ciclos em grafos | grafo de espera, condições de Coffman, ordenação de locks | detector de ciclos no grafo de espera |
| 07 | Correção de objetos concorrentes | equivalência a uma execução sequencial | serializabilidade, linearizabilidade, consistência sequencial | verificador de linearizabilidade para históricos pequenos |
| 08 | Sem locks | hierarquia de consenso | compare-and-swap, pilha lock-free, problema ABA | pilha com CAS em linguagem com threads reais |
| 09 | Tempo sem relógio global | *happened-before* como ordem parcial | relógios de Lamport e vetoriais | simulador de troca de mensagens com relógios |
| 10 | Impossibilidades | provas por indistinguibilidade | Dois Generais, FLP, CAP | simulação dos Dois Generais com perda de mensagens |
| 11 | **Idempotência e retentativas** | $f(f(x)) = f(x)$, operadores de fecho | entrega *at-least-once*, chaves de idempotência, *exactly-once* efetivo | servidor que deduplica pedidos repetidos |
| 12 | Consenso | interseção de quóruns | Paxos, Raft, replicação de log | Raft simplificado em simulação |
| 13 | Convergência sem coordenação | semirreticulados: associativo, comutativo, idempotente | CRDTs, teorema CALM | contador G-Counter, conjunto OR-Set e teste de convergência |
| 14 | Verificar em vez de confiar | lógica temporal | TLA+, *model checking* | especificação TLA+ de Peterson ou de um protocolo da trilha |

## Por que a idempotência aparece na nota 11

A nota 10 mostra que, em uma rede com perda de mensagens, o remetente não consegue saber se o pedido chegou. A saída prática é reenviar. Reenviar só é seguro quando aplicar a mesma operação duas vezes tem o mesmo efeito que aplicar uma vez. É aí que a idempotência deixa de ser curiosidade algébrica e passa a sustentar uma decisão de projeto. A nota 13 depende dela: um CRDT converge porque a operação de mesclagem é comutativa, associativa **e** idempotente.

## Linguagens

- **Notas 01 a 07, 09 a 13:** Python, só com a biblioteca padrão. Os programas simulam a concorrência de forma determinística, enumerando ordens e intercalações. Isso permite ver *todos* os resultados possíveis, e não só o que uma execução real produziu por acaso.
- **Nota 08:** uma linguagem com threads reais e operações atômicas expostas (Go, Rust ou Java), porque o tema é o próprio hardware.
- **Nota 14:** TLA+.
