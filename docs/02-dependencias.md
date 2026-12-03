# Quais passos podem avançar sem esperar?

Em 1958, a Marinha dos Estados Unidos precisava coordenar milhares de tarefas no programa de mísseis Polaris. A equipe desenhou cada tarefa como um ponto e cada exigência do tipo "isto precisa terminar antes daquilo" como uma seta. O método recebeu o nome de PERT. No ano seguinte, Kelley e Walker publicaram o CPM com a mesma ideia para obras industriais. Em 1962, Kahn descreveu como um computador encontra uma ordem que respeita todas as setas. [Malcolm et al., 1959](https://doi.org/10.1287/opre.7.5.646) · [Kelley & Walker, 1959](https://doi.org/10.1145/1460299.1460318) · [Kahn, 1962](https://doi.org/10.1145/368996.369025)

Na nota 01, a regra "A antes de C" apareceu como uma frase. Aqui ela vira uma seta, e o desenho responde a duas perguntas: quais ordens são permitidas e quais passos podem acontecer ao mesmo tempo.

## Setas e ordem parcial

Escreva $a \to b$ para dizer que $a$ precisa acontecer antes de $b$. Se $a \to b$ e $b \to c$, então $a$ também precisa acontecer antes de $c$, mesmo sem uma seta direta. Chamamos de $a \prec b$ (lê-se "$a$ precede $b$") a afirmação "existe um caminho de setas de $a$ até $b$". O símbolo $\prec$ é usado no lugar de $<$ para não confundir essa relação entre passos com a comparação entre números. Essa relação tem duas propriedades:

- **Irreflexiva:** nenhum passo acontece antes de si mesmo, isto é, nunca vale $a \prec a$.
- **Transitiva:** se $a \prec b$ e $b \prec c$, então $a \prec c$.

Uma relação com essas duas propriedades é uma **ordem parcial estrita**. A palavra *parcial* é o ponto central: pode haver dois passos $a$ e $b$ sem caminho em nenhum sentido. Dizemos que eles são **incomparáveis**. Nada obriga um a vir antes do outro.

Se as setas formarem um ciclo, como $a \to b \to c \to a$, teríamos $a \prec a$. A irreflexividade falha e nenhuma ordem consegue respeitar as setas. Por isso, um grafo de dependências precisa ser **acíclico**, o que em inglês se abrevia como DAG (*directed acyclic graph*). O ciclo volta na nota 06, onde aparece como deadlock.

## Ordens permitidas são extensões lineares

Uma ordem de execução coloca todos os passos em fila. Ela respeita o grafo se, sempre que $a \prec b$, $a$ aparece antes de $b$ na fila. Essa fila é uma **extensão linear** da ordem parcial: ela completa a ordem decidindo, para cada par incomparável, quem vem primeiro. As "ordens permitidas" da nota 01 são exatamente as extensões lineares.

## O algoritmo de Kahn

Para encontrar uma extensão linear, repita até acabar:

1. Escolha um passo que não tem setas chegando. Ele está **pronto**.
2. Coloque esse passo na fila e apague as setas que saem dele.

Se o processo parar antes de todos os passos entrarem na fila, sobrou um ciclo. Quando há mais de um passo pronto, a escolha é livre. Essa liberdade é exatamente o espaço da concorrência: passos prontos ao mesmo tempo não esperam um pelo outro.

Se, em vez de escolher um passo pronto, executarmos todos os prontos juntos, o grafo se divide em **ondas**. O número de ondas é o menor tempo total possível quando cada passo leva uma unidade de tempo e há executores suficientes.

Dentro de uma onda, nenhum passo depende de outro. Isso não quer dizer que só passos da mesma onda possam rodar juntos. Dois passos incomparáveis em ondas diferentes também podem se sobrepor. Além disso, quando as durações são diferentes, esperar a onda inteira terminar desperdiça tempo: um escalonador real começa cada passo assim que as dependências **dele** terminam. Por isso, as ondas servem como limite mínimo de tempo, e não como plano de execução. Esse limite é dado pela cadeia de setas mais longa, que o PERT e o CPM chamam de **caminho crítico**.

## Quando a liberdade é segura

Dois passos incomparáveis podem trocar de lugar. A nota 01 mostrou que trocar a ordem pode mudar o resultado. As duas ideias respondem a perguntas diferentes. O grafo diz se a troca é **permitida**. As operações dizem se a troca **muda o resultado**. Ser incomparável não torna dois passos comutativos, e as quatro combinações existem:

| | Comutam | Não comutam |
| --- | --- | --- |
| **Incomparáveis** | seguro: concorrência sem risco | **perigo**: o resultado depende da ordem que acontecer |
| **Comparáveis** | seta desnecessária: proíbe uma troca inofensiva e perde concorrência | seguro: a seta garante a ordem certa |

A célula de perigo é o problema central da concorrência. O resultado abaixo diz como evitá-la:

> **Se todo par de passos incomparáveis comuta, todas as extensões lineares produzem o mesmo resultado.**

O argumento é o seguinte. Tome duas extensões lineares $L_1$ e $L_2$. Enquanto elas forem diferentes, existe em $L_1$ um par de vizinhos $x, y$ que aparece em ordem inversa em $L_2$. Como as duas filas respeitam o grafo, $x$ e $y$ não têm caminho entre si, ou seja, são incomparáveis. Trocar esses vizinhos em $L_1$ gera outra extensão linear com o mesmo resultado, porque $x$ e $y$ comutam. Cada troca reduz o número de pares invertidos, então uma quantidade finita de trocas transforma $L_1$ em $L_2$ sem alterar o resultado.

A comutatividade é uma hipótese que precisa ser verificada para cada par incomparável. Ela não vem de graça. A condição também é suficiente, mas não necessária: para um estado inicial específico, dois passos que não comutam em geral podem coincidir por acaso. "Valor absoluto" e "trocar o sinal" não comutam, mas partindo de 0 as duas ordens dão 0.

## Exercício · Ondas e resultados

Comece em zero. A soma 1, B multiplica por 3, C soma 2 e D soma 4. As setas são $A \to B$, $A \to C$ e $C \to D$.

1. Desenhe o grafo e liste, onda por onda, os passos prontos.
2. Liste todas as ordens permitidas e calcule o valor final de cada uma.
3. Quais pares de passos são incomparáveis? Eles comutam?
4. Você quer o mesmo resultado em qualquer ordem permitida. Proponha uma solução que acrescenta uma seta e outra que troca uma operação. Qual delas preserva mais concorrência?

### Conferência

Ondas: **A** · **B, C** · **D**. São quatro passos executados em três ondas.

| Ordem | Passos | Valor final |
| --- | --- | --- |
| A, B, C, D | 0 → 1 → 3 → 5 → 9 | 9 |
| A, C, B, D | 0 → 1 → 3 → 9 → 13 | 13 |
| A, C, D, B | 0 → 1 → 3 → 7 → 21 | 21 |

Os pares incomparáveis são B–C e B–D. Nenhum deles comuta, porque multiplicar por 3 e somar uma constante dão resultados diferentes conforme a ordem.

**Solução com seta:** acrescente $B \to C$. Resta uma única ordem, A, B, C, D, com valor 9. O custo é que as ondas viram **A** · **B** · **C** · **D**, e nada mais acontece em paralelo.

**Solução com operação:** troque B por "soma 3". Todas as operações passam a ser somas, que comutam entre si. As três ordens dão 10, e as ondas continuam **A** · **B, C** · **D**.

A segunda solução preserva a concorrência. Essa escolha vai reaparecer ao longo de todo o estudo: para garantir um resultado único, ou **coordenamos**, acrescentando setas que forçam a espera, ou **desenhamos operações que comutam**, dispensando a espera. Sistemas distribuídos inteiros, como os CRDTs da nota 13, são construídos a partir da segunda opção.

O programa [code/02_dependencies.py](../code/02_dependencies.py) reproduz as ondas, a tabela e as duas soluções.

## Da conta à decisão

O grafo diz quem pode avançar sem esperar. A comutatividade diz se essa liberdade é segura. Até aqui, cada passo era indivisível. Na próxima nota, abrimos um passo como `x = x + 1` e vemos que ele é feito de leitura, cálculo e escrita. Quando dois desses passos se intercalam, aparecem resultados que nenhuma ordem sequencial produziria.
