# Por que `x = x + 1` não é uma operação só?

Entre 1985 e 1987, o Therac-25, uma máquina de radioterapia controlada por software, aplicou doses muitas vezes maiores que as prescritas em pelo menos seis pacientes. Ao menos três deles morreram. Uma das falhas apontadas por Leveson e Turner era uma **condição de corrida**: duas tarefas do programa se intercalavam de um jeito que nenhum teste tinha exercitado, e a máquina chegava a um estado que nenhuma execução sequencial produziria. [Leveson & Turner, 1993](https://doi.org/10.1109/MC.1993.274940)

Nas notas 01 e 02, cada operação era indivisível. Esta nota a divide em passos menores e faz três perguntas matemáticas. Quando dois passos comutam? Quantas misturas de passos existem? Quais delas dão o resultado errado?

## O estado como vetor e os passos como funções

Na nota 01, o estado era um número $x$ e as operações eram funções $\mathbb{Z} \to \mathbb{Z}$. Para executar `x = f(x)`, o processador usa um **registrador**, uma memória privada do processo. Com dois processos, P e Q, o estado passa a ser um vetor

$$s = (x, p, q),$$

em que $x$ é compartilhado e $p$ e $q$ são os registradores de P e de Q. A atribuição `x = f(x)` executada por P se divide em três funções do estado:

| Passo | Função | Lê | Escreve |
| --- | --- | --- | --- |
| ler | $L_P(x, p, q) = (x, x, q)$ | $x$ | $p$ |
| calcular | $C_P(x, p, q) = (x, f(p), q)$ | $p$ | $p$ |
| escrever | $E_P(x, p, q) = (p, p, q)$ | $p$ | $x$ |

Compondo na ordem certa, recuperamos a operação inteira:

$$(E_P \circ C_P \circ L_P)(x, p, q) = E_P(C_P(x, x, q)) = E_P(x, f(x), q) = (f(x), f(x), q).$$

A coordenada $x$ virou $f(x)$, como esperado. Uma operação da nota 01 é, portanto, a **composição** de três passos menores. Os passos de Q, $L_Q$, $C_Q$ e $E_Q$, são definidos do mesmo jeito sobre a coordenada $q$.

## Quando dois passos comutam

Cada passo $a$ tem um **conjunto de leitura** $R_a$, as coordenadas de que o resultado depende, e um **conjunto de escrita** $W_a$, as coordenadas que ele altera. Em 1966, Bernstein formulou condições sobre esses conjuntos para decidir se dois trechos de programa podem rodar em paralelo. [Bernstein, 1966](https://doi.org/10.1109/PGEC.1966.264565)

> **Lema (condições de Bernstein).** Se $R_a \cap W_b = \varnothing$, $W_a \cap R_b = \varnothing$ e $W_a \cap W_b = \varnothing$, então $a \circ b = b \circ a$.

**Demonstração.** O passo $a$ substitui as coordenadas de $W_a$ por valores calculados a partir das coordenadas de $R_a$, e mantém as demais. Vale o mesmo para $b$. Aplicando $a$ e depois $b$: como $b$ lê apenas $R_b$ e $R_b \cap W_a = \varnothing$, $b$ encontra os mesmos valores que encontraria no estado original. Aplicando $b$ e depois $a$: pelo mesmo argumento, $a$ encontra os valores originais de $R_a$. Nas duas ordens, $W_a$ recebe o mesmo valor, $W_b$ recebe o mesmo valor, e como $W_a \cap W_b = \varnothing$, uma escrita não apaga a outra. As demais coordenadas não mudam. Os dois estados finais são iguais. ∎

Quando alguma das interseções não é vazia, dizemos que os passos estão em **conflito**. Aplicando o lema aos pares formados por um passo de P e um de Q:

| Par | Interseção não vazia | Conclusão |
| --- | --- | --- |
| $C_P$ e qualquer passo de Q | nenhuma: $C_P$ só toca $p$ | comutam |
| $L_P$ e $L_Q$ | nenhuma: os dois só leem $x$ | comutam |
| $L_P$ e $E_Q$ | $R_{L_P} \cap W_{E_Q} = \{x\}$ | conflito |
| $E_P$ e $L_Q$ | $W_{E_P} \cap R_{L_Q} = \{x\}$ | conflito |
| $E_P$ e $E_Q$ | $W_{E_P} \cap W_{E_Q} = \{x\}$ | conflito |

O lema dá uma condição suficiente. Para mostrar que um conflito realmente impede a comutação, basta um contraexemplo, como na nota 01. Para $L_P$ e $E_Q$:

$$(E_Q \circ L_P)(x, p, q) = E_Q(x, x, q) = (q, x, q), \qquad (L_P \circ E_Q)(x, p, q) = L_P(q, p, q) = (q, q, q).$$

Os resultados diferem na coordenada $p$ sempre que $x \neq q$. Ler antes ou depois da escrita do outro processo muda o que P vê.

Esse é o ponto central da nota. **As operações inteiras podem comutar e, mesmo assim, seus passos entrarem em conflito.** "Somar 1" comuta com "somar 1", mas $E_P$ não comuta com $L_Q$.

## Contando intercalações: caminhos numa grade

Cada processo executa seus três passos na ordem, e entre os passos de P e os de Q não há regra. Pela nota 02, isso é uma ordem parcial formada por duas cadeias, e cada **intercalação** é uma extensão linear.

Para contar, represente uma intercalação como um caminho numa grade. O ponto $(i, j)$ significa "P já executou $i$ passos e Q já executou $j$". Um passo de P anda uma casa para a direita, e um passo de Q anda uma casa para cima. Toda intercalação é um caminho de $(0, 0)$ até $(3, 3)$ que só anda para a direita ou para cima, e todo caminho assim é uma intercalação.

```
 Q
 3  ●───●───●───●
    │   │   │   │
 2  ●───●───●───●
    │   │   │   │
 1  ●───●───●───●
    │   │   │   │
 0  ●───●───●───●
    0   1   2   3   P
```

> **Proposição.** Dois processos com $m$ e $n$ passos têm $\binom{m+n}{m}$ intercalações.

**Demonstração.** Um caminho tem $m + n$ movimentos, dos quais exatamente $m$ são para a direita. Escolher quais posições são para a direita determina o caminho inteiro. Há $\binom{m+n}{m}$ maneiras de escolher. ∎

Para $m = n = 3$, são $\binom{6}{3} = 20$ intercalações. Com $k$ processos de $n$ passos cada, o mesmo argumento escolhe primeiro as $n$ posições do processo 1 entre $kn$, depois as do processo 2 entre as que sobraram, e assim por diante:

$$\binom{kn}{n}\binom{(k-1)n}{n}\cdots\binom{n}{n} = \frac{(kn)!}{(n!)^k}.$$

Esse número cresce depressa. Pela fórmula de Stirling, $\binom{2n}{n} \approx \dfrac{4^n}{\sqrt{\pi n}}$: cada passo a mais em cada processo multiplica a contagem por quase 4.

| Passos por processo | 2 processos | 3 processos |
| --- | --- | --- |
| 3 | 20 | 1.680 |
| 5 | 252 | 756.756 |
| 10 | 184.756 | ≈ 5,6 trilhões |

Cada execução real percorre um único caminho. Por isso, testar não basta para encontrar condições de corrida.

## Quais caminhos perdem a atualização

Suponha que P e Q executem `x = x + 1` a partir de $x = 0$. O resultado correto é 2.

> **Teorema.** Uma intercalação termina com $x = 2$ se e somente se o caminho passa por $(3, 0)$ ou por $(0, 3)$, isto é, se e somente se um processo termina antes de o outro começar. Todas as outras terminam com $x = 1$.

**Demonstração.** Se o caminho passa por $(3, 0)$, P executou os três passos antes de Q ler. Q lê 1 e escreve 2. O caso $(0, 3)$ é simétrico.

Se o caminho não passa por nenhum dos dois cantos, considere o primeiro ponto em que $i \ge 1$ e $j \ge 1$. Ele existe, porque o caminho termina em $(3, 3)$. Esse ponto tem $i \le 2$ e $j \le 2$: se tivesse $i = 3$, o ponto anterior seria $(3, 0)$, e se tivesse $j = 3$, seria $(0, 3)$. Nesse momento os dois processos já leram ($i, j \ge 1$) e nenhum escreveu ($i, j \le 2$). Logo os dois leram $x = 0$, os dois calculam 1, e as duas escritas gravam 1. ∎

```
 Q
 3  ●───●───●───●
    │   │   │   │
 2  ●───■───■───●      ■ = os dois leram e nenhum escreveu
    │   │   │   │
 1  ●───■───■───●      todo caminho que entra em ■ perde uma atualização
    │   │   │   │
 0  ●───●───●───●
    0   1   2   3   P
```

Só 2 dos 20 caminhos evitam a região ■. As outras **18** intercalações produzem a **atualização perdida**: uma escrita apaga a outra.

## Atomicidade

Um passo é **atômico** quando nenhum outro passo pode acontecer no meio dele. Tornar `x = f(x)` atômico significa trocar $E_P \circ C_P \circ L_P$ por um único passo $A_P(x) = f(x)$. A grade encolhe de $3 \times 3$ para $1 \times 1$ e sobram $\binom{2}{1} = 2$ caminhos, que são as duas ordens sequenciais. A região ■ desaparece.

A atomicidade não escolhe a ordem. Se $A_P$ e $A_Q$ não comutam, os dois caminhos continuam dando resultados diferentes, e as alavancas da nota 02 continuam valendo: acrescentar uma seta ou trocar as operações. Na computação, a atomicidade é obtida por exclusão mútua (nota 05) ou por instruções atômicas do processador (nota 08).

## Exercício · Somar e dobrar ao mesmo tempo

Comece com $x = 1$. P executa `x = x + 1` e Q executa `x = 2 * x`.

1. Escreva $L_Q$, $C_Q$ e $E_Q$ como funções de $(x, p, q)$ e verifique que $E_Q \circ C_Q \circ L_Q$ dobra $x$.
2. Use as condições de Bernstein para listar os pares em conflito.
3. Quantas intercalações existem? Usando a grade, diga quais valores finais são possíveis e quantas intercalações levam a cada um.
4. Quais desses valores nenhuma ordem sequencial produz? Com atribuições atômicas, quais sobram, e o que garante sempre $x = 4$?

### Conferência

**1.** $L_Q(x, p, q) = (x, p, x)$, $C_Q(x, p, q) = (x, p, 2q)$ e $E_Q(x, p, q) = (q, p, q)$. A composição dá $E_Q(x, p, 2x) = (2x, p, 2x)$.

**2.** Os mesmos três pares do texto: $L_P$ com $E_Q$, $E_P$ com $L_Q$ e $E_P$ com $E_Q$. Os conjuntos de leitura e escrita não dependem de qual $f$ cada processo calcula.

**3.** São $\binom{6}{3} = 20$ intercalações.

| Caminho | Intercalações | Valor final |
| --- | --- | --- |
| passa por $(3, 0)$: P antes de Q | 1 | $(1 + 1) \cdot 2 = 4$ |
| passa por $(0, 3)$: Q antes de P | 1 | $2 \cdot 1 + 1 = 3$ |
| entra na região ■ | 18 | 2 |

Pelo argumento do teorema, na região ■ os dois processos leram $x = 1$ antes de qualquer escrita. P calcula $1 + 1 = 2$ e Q calcula $2 \cdot 1 = 2$. Seja qual for a última escrita, $x$ termina em 2.

**4.** O valor 2 não vem de nenhuma ordem sequencial. Com atribuições atômicas, sobram 3 e 4, porque somar 1 e dobrar não comutam (nota 01). Para garantir 4, acrescente a seta $P \to Q$ (nota 02).

O programa [code/03_interleavings.py](../code/03_interleavings.py) confere o lema de Bernstein em todos os pares de passos, desenha caminhos na grade, enumera as 20 intercalações dos dois exemplos, refaz o exercício com passos atômicos e compara a contagem com a aproximação de Stirling.

## Da conta à decisão

Pelo lema, dois passos sem conflito comutam. Então, duas intercalações que diferem apenas pela troca de passos vizinhos sem conflito terminam no mesmo estado, pelo mesmo argumento da nota 02. Na próxima nota, essa troca vira uma **relação de equivalência** entre intercalações. As classes dessa relação são os **traços de Mazurkiewicz**, e para verificar um programa concorrente basta examinar uma intercalação de cada classe.
