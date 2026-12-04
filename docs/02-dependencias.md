# Quais passos podem avançar sem esperar?

Em 1958, a Marinha dos Estados Unidos precisava coordenar milhares de tarefas no programa de mísseis Polaris. A equipe desenhou cada tarefa como um ponto e cada exigência do tipo "isto precisa terminar antes daquilo" como uma seta. O método recebeu o nome de PERT. No ano seguinte, Kelley e Walker publicaram o CPM com a mesma ideia para obras industriais. Em 1962, Kahn descreveu como um computador encontra uma ordem que respeita todas as setas. [Malcolm et al., 1959](https://doi.org/10.1287/opre.7.5.646) · [Kelley & Walker, 1959](https://doi.org/10.1145/1460299.1460318) · [Kahn, 1962](https://doi.org/10.1145/368996.369025)

Na nota 01, a regra "A antes de C" apareceu como uma frase. Aqui ela vira uma seta, e a matemática das ordens parciais responde a três perguntas: quais ordens são permitidas, quantas existem e quantos passos podem acontecer ao mesmo tempo.

## Setas e ordem parcial

Escreva $a \to b$ para dizer que $a$ precisa acontecer antes de $b$. Se $a \to b$ e $b \to c$, então $a$ também precisa acontecer antes de $c$, mesmo sem uma seta direta. Chamamos de $a \prec b$ (lê-se "$a$ precede $b$") a afirmação "existe um caminho de setas de $a$ até $b$". O símbolo $\prec$ é usado no lugar de $<$ para não confundir essa relação entre passos com a comparação entre números. Essa relação tem duas propriedades:

- **Irreflexiva:** nenhum passo acontece antes de si mesmo, isto é, nunca vale $a \prec a$.
- **Transitiva:** se $a \prec b$ e $b \prec c$, então $a \prec c$.

Uma relação com essas duas propriedades é uma **ordem parcial estrita**. A palavra *parcial* é o ponto central: pode haver dois passos $a$ e $b$ sem caminho em nenhum sentido. Dizemos que eles são **incomparáveis**. Nada obriga um a vir antes do outro.

Se as setas formarem um ciclo, como $a \to b \to c \to a$, teríamos $a \prec a$. A irreflexividade falha e nenhuma ordem consegue respeitar as setas. Por isso, um grafo de dependências precisa ser **acíclico**, o que em inglês se abrevia como DAG (*directed acyclic graph*). O ciclo volta na nota 06, onde aparece como deadlock.

Um elemento $m$ é **minimal** quando nenhum outro o precede, isto é, quando não existe $a$ com $a \prec m$. Em termos de setas, nenhum caminho chega em $m$.

> **Lema.** Todo conjunto finito e não vazio com uma ordem parcial estrita tem pelo menos um elemento minimal.

**Demonstração.** Escolha qualquer $a_1$. Se ele não é minimal, existe $a_2 \prec a_1$. Se $a_2$ não é minimal, existe $a_3 \prec a_2$, e assim por diante. Os elementos dessa sequência são todos diferentes: se $a_i = a_j$ com $i < j$, a transitividade daria $a_j \prec a_i = a_j$, o que contradiz a irreflexividade. Como o conjunto é finito, a sequência para, e ela só para num elemento minimal. ∎

## Ordens permitidas são extensões lineares

Uma ordem de execução coloca todos os passos em fila. Ela respeita o grafo se, sempre que $a \prec b$, $a$ aparece antes de $b$ na fila. Essa fila é uma **extensão linear** da ordem parcial: ela completa a ordem decidindo, para cada par incomparável, quem vem primeiro. As "ordens permitidas" da nota 01 são exatamente as extensões lineares.

## O algoritmo de Kahn

Para encontrar uma extensão linear, repita até acabar:

1. Escolha um passo que não tem setas chegando, isto é, um elemento minimal. Ele está **pronto**.
2. Coloque esse passo na fila e apague as setas que saem dele.

O lema garante que, enquanto restarem passos e não houver ciclo, sempre existe um passo pronto. Por isso o algoritmo nunca trava num grafo acíclico. Se ele travar, sobrou um ciclo. Quando há mais de um passo pronto, a escolha é livre. Essa liberdade é exatamente o espaço da concorrência: passos prontos ao mesmo tempo não esperam um pelo outro.

## Quantas ordens permitidas existem?

Escreva $e(P)$ para o número de extensões lineares de uma ordem parcial $P$.

> **Proposição.** $e(\varnothing) = 1$ e, para $P$ não vazio,
> $$e(P) = \sum_{m \text{ minimal em } P} e(P \setminus \{m\}).$$

**Demonstração.** O primeiro passo de qualquer extensão linear precisa ser minimal: se algum $a \prec b$ e $b$ viesse primeiro, $a$ ficaria depois de $b$. Retirando esse primeiro passo $m$, o que sobra é uma extensão linear de $P \setminus \{m\}$. Na direção contrária, colocar um elemento minimal $m$ na frente de qualquer extensão linear de $P \setminus \{m\}$ dá uma extensão linear de $P$. Essa correspondência é uma bijeção, então as contagens são iguais. ∎

A recorrência é a contagem das escolhas do algoritmo de Kahn. Três casos ajudam a ter noção dos tamanhos:

- **Cadeia** de $n$ passos, com tudo comparável: $e = 1$. Há uma única fila.
- **Anticadeia** de $n$ passos, com nada comparável: todos são minimais, então $e(n) = n \cdot e(n-1) = n!$.
- **Duas cadeias** independentes de $m$ e $n$ passos: $e = \binom{m+n}{m}$. A demonstração está na nota 03, onde esse caso descreve dois programas rodando ao mesmo tempo.

Toda ordem parcial com $n$ elementos fica entre os dois extremos: $1 \le e(P) \le n!$. Quanto mais pares incomparáveis, mais perto de $n!$.

## Ondas: altura e largura

Se, em vez de escolher um passo pronto, executarmos todos os prontos juntos, o grafo se divide em **ondas**. A onda 1 reúne os elementos minimais. A onda $k$ reúne os elementos que ficam minimais depois de retirar as ondas $1, \dots, k-1$.

Duas medidas da ordem parcial explicam as ondas. Uma **cadeia** é um conjunto de passos em que todo par é comparável. Uma **anticadeia** é um conjunto em que nenhum par é comparável. A **altura** $h$ é o tamanho da maior cadeia, e a **largura** $w$ é o tamanho da maior anticadeia.

> **Teorema (Mirsky, 1971).** O número de ondas é igual à altura $h$.

**Demonstração.** Primeiro, cada onda é uma anticadeia: se $a \prec b$ estivessem na mesma onda $k$, $b$ não seria minimal no momento da onda $k$, porque $a$ ainda não teria saído. Logo uma cadeia tem no máximo um passo em cada onda, e uma cadeia de tamanho $h$ precisa de pelo menos $h$ ondas.

Na outra direção, todo passo $b$ da onda $k > 1$ tem algum $a$ na onda $k-1$ com $a \prec b$, senão $b$ já seria minimal antes. Repetindo o argumento a partir de $a$, chegamos a uma cadeia com um passo em cada onda $1, \dots, k$. Então a última onda produz uma cadeia de tamanho igual ao número de ondas, e esse número é no máximo $h$. ∎ [Mirsky, 1971](https://doi.org/10.1080/00029890.1971.11992886)

Na linguagem do PERT e do CPM, a maior cadeia é o **caminho crítico**: com passos de uma unidade de tempo e executores suficientes, nenhum cronograma termina em menos de $h$ unidades. A largura mede o outro lado. Nunca há mais de $w$ passos incomparáveis entre si, então $w$ é o máximo de passos que podem estar rodando ao mesmo tempo. O teorema de Dilworth (1950) completa o quadro: $w$ também é o menor número de cadeias que cobrem todos os passos. [Dilworth, 1950](https://doi.org/10.2307/1969503)

As ondas são um limite, e não um plano de execução. Dois passos incomparáveis em ondas diferentes também podem se sobrepor. Quando as durações são diferentes, um escalonador real começa cada passo assim que as dependências **dele** terminam, sem esperar a onda inteira.

## Quando a liberdade é segura

Dois passos incomparáveis podem trocar de lugar. A nota 01 mostrou que trocar a ordem pode mudar o resultado. As duas ideias respondem a perguntas diferentes. O grafo diz se a troca é **permitida**. As operações dizem se a troca **muda o resultado**. Ser incomparável não torna dois passos comutativos, e as quatro combinações existem:

| | Comutam | Não comutam |
| --- | --- | --- |
| **Incomparáveis** | seguro: concorrência sem risco | **perigo**: o resultado depende da ordem que acontecer |
| **Comparáveis** | seta desnecessária: proíbe uma troca inofensiva e perde concorrência | seguro: a seta garante a ordem certa |

A célula de perigo é o problema central da concorrência. O teorema abaixo diz como evitá-la.

> **Teorema.** Se todo par de passos incomparáveis comuta, todas as extensões lineares produzem o mesmo resultado.

**Demonstração.** Tome duas extensões lineares $L_1$ e $L_2$. Enquanto elas forem diferentes, existe em $L_1$ um par de vizinhos $x, y$ que aparece em ordem inversa em $L_2$. Como as duas filas respeitam o grafo, $x$ e $y$ não têm caminho entre si, ou seja, são incomparáveis. Trocar esses vizinhos em $L_1$ gera outra extensão linear com o mesmo resultado, porque $x$ e $y$ comutam. Cada troca reduz em 1 o número de pares invertidos, então uma quantidade finita de trocas transforma $L_1$ em $L_2$ sem alterar o resultado. ∎

A comutatividade é uma hipótese que precisa ser verificada para cada par incomparável. Ela não vem de graça. A condição também é suficiente, mas não necessária: para um estado inicial específico, dois passos que não comutam em geral podem coincidir por acaso. "Valor absoluto" e "trocar o sinal" não comutam, mas partindo de 0 as duas ordens dão 0.

## Comutar, em contas

Para verificar a hipótese do teorema, precisamos de um critério de comutação. Todas as operações desta nota têm a forma $f(x) = ax + b$, chamada **função afim**. Somar $k$ é $a = 1$, $b = k$. Multiplicar por $c$ é $a = c$, $b = 0$.

Aplicando $f$ e depois $g$:

$$g(f(x)) = a_g(a_f x + b_f) + b_g = a_g a_f \, x + (a_g b_f + b_g).$$

A composição de duas funções afins é outra função afim. Trocando a ordem, o coeficiente de $x$ continua $a_f a_g$, e o termo constante vira $a_f b_g + b_f$. Igualando os dois termos constantes:

> **Proposição.** $f$ e $g$ comutam se e somente se $b_f(a_g - 1) = b_g(a_f - 1)$.

Os casos da nota 01 saem direto da fórmula:

- **Duas somas** ($a_f = a_g = 1$): os dois lados valem 0, então sempre comutam.
- **Duas multiplicações** ($b_f = b_g = 0$): os dois lados valem 0, então sempre comutam.
- **Somar $k$ e multiplicar por $c$:** a condição vira $k(c - 1) = 0$. Elas só comutam se $k = 0$ ou $c = 1$, isto é, quando uma delas não faz nada.

A diferença entre as duas ordens também tem fórmula:

$$g(f(x)) - f(g(x)) = b_f(a_g - 1) - b_g(a_f - 1).$$

Ela não depende de $x$. Para "multiplicar por $c$" seguido de "somar $k$", comparado com a ordem inversa, a diferença é $-k(c - 1)$. Trocar a ordem desses dois passos sempre muda o resultado pelo mesmo valor, qualquer que seja o estado inicial.

## Exercício · Ondas, contagens e fórmulas

A soma 1, B multiplica por 3, C soma 2 e D soma 4. As setas são $A \to B$, $A \to C$ e $C \to D$.

1. Liste as ondas. Calcule a altura e a largura e confira o teorema de Mirsky.
2. Use a recorrência para calcular $e(P)$.
3. Para cada ordem permitida, escreva o resultado como uma função afim do estado inicial $x$. Depois calcule os valores para $x = 0$.
4. Quais pares de passos são incomparáveis? Use o critério afim para decidir se comutam e explique, pela fórmula da diferença, quanto o resultado muda a cada troca.
5. Você quer o mesmo resultado em qualquer ordem permitida. Proponha uma solução que acrescenta uma seta e outra que troca uma operação. Qual delas preserva mais concorrência?

### Conferência

**1.** Ondas: **A** · **B, C** · **D**. A maior cadeia é $A \prec C \prec D$, então $h = 3$, que é igual ao número de ondas. As maiores anticadeias são $\{B, C\}$ e $\{B, D\}$, então $w = 2$: nunca mais de dois passos rodam ao mesmo tempo.

**2.** O único minimal é A, então $e(P) = e(\{B, C, D\})$. Nesse conjunto, os minimais são B e C:

$$e(\{B, C, D\}) = e(\{C, D\}) + e(\{B, D\}) = 1 + 2 = 3.$$

$\{C, D\}$ é uma cadeia, com 1 extensão, e $\{B, D\}$ é uma anticadeia, com $2! = 2$.

**3.** Compondo as funções afins na ordem da fila:

| Ordem | Função do estado inicial | Valor com $x = 0$ |
| --- | --- | --- |
| A, B, C, D | $3(x + 1) + 2 + 4 = 3x + 9$ | 9 |
| A, C, B, D | $3(x + 1 + 2) + 4 = 3x + 13$ | 13 |
| A, C, D, B | $3(x + 1 + 2 + 4) = 3x + 21$ | 21 |

**4.** Os pares incomparáveis são B–C e B–D. Para B e C, o critério dá $2 \cdot (3 - 1) = 4 \neq 0$, e para B e D, $4 \cdot (3 - 1) = 8 \neq 0$. Nenhum par comuta. Passar de A, B, C, D para A, C, B, D troca B com C e soma $2 \cdot (3 - 1) = 4$ ao resultado. Passar de A, C, B, D para A, C, D, B troca B com D e soma $4 \cdot (3 - 1) = 8$. As diferenças da tabela, $13 - 9 = 4$ e $21 - 13 = 8$, são exatamente essas, para qualquer $x$.

**5.** **Solução com seta:** acrescente $B \to C$. A altura sobe para 4, a largura cai para 1, e resta uma única ordem, com resultado $3x + 9$. Nada mais acontece em paralelo.

**Solução com operação:** troque B por "soma 3". Todas as operações passam a ser somas, com $a = 1$, e o critério garante que todas comutam. As três ordens dão $x + 10$. A altura continua 3 e a largura continua 2.

A segunda solução preserva a concorrência. Essa escolha vai reaparecer ao longo de todo o estudo: para garantir um resultado único, ou **coordenamos**, acrescentando setas que aumentam a altura, ou **desenhamos operações que comutam**, dispensando a espera. Sistemas distribuídos inteiros, como os CRDTs da nota 13, são construídos a partir da segunda opção.

O programa [code/02_dependencies.py](../code/02_dependencies.py) confere a recorrência de $e(P)$, o teorema de Mirsky e o critério afim, e reproduz a tabela e as duas soluções.

## Da conta à decisão

O grafo diz quem pode avançar sem esperar, e a contagem diz quantas ordens existem. A comutatividade diz se essa liberdade é segura. Até aqui, cada passo era indivisível. Na próxima nota, escrevemos `x = x + 1` como a composição de três funções sobre o estado, ler, calcular e escrever, e mostramos que operações que comutam podem ter passos que não comutam.
