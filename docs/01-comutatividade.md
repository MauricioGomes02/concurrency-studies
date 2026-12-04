# Quando trocar a ordem muda o resultado?

Se você desenhar duas linhas com três quadrados em cada uma, pode virar o desenho e enxergar três linhas com dois quadrados. A contagem fica igual. Em *Os Elementos*, Euclides demonstra que trocar a ordem dos fatores preserva o produto. Em 1814, Servois discutiu a troca de ordem entre **operações**. Essa segunda ideia permite fazer a mesma pergunta sobre ações que transformam um valor. [Euclides, Livro VII, prop. 16](https://mathcs.clarku.edu/~djoyce/elements/bookVII/propVII16.html) · [Servois, 1814](https://www.numdam.org/item/AMPA_1814-1815__5__93_0/)

## Duas operações sobre um estado

Neste estudo, o **estado** é um número inteiro $x$. Cada operação é uma função $f: \mathbb{Z} \to \mathbb{Z}$ que transforma esse número. Aplicar $f$ primeiro e $g$ depois é a **composição**

$$(g \circ f)(x) = g(f(x)).$$

A notação se lê da direita para a esquerda: em $g \circ f$, quem age primeiro é $f$.

Duas operações **comutam** quando a ordem não importa, isto é, quando $g \circ f = f \circ g$. Igualdade entre funções quer dizer igualdade **em todo ponto**:

$$f \text{ e } g \text{ comutam} \iff \text{para todo } x \in \mathbb{Z},\ g(f(x)) = f(g(x)).$$

### Somar 1 e somar 2

Em uma ordem, obtemos $(x+1)+2=x+3$. Na outra, obtemos $(x+2)+1=x+3$. Como as duas expressões são iguais para todo $x$, as operações **comutam**.

O mesmo vale para quaisquer somas. Escreva $t_k(x) = x + k$ para "somar $k$", uma **translação**. Então

$$(t_j \circ t_k)(x) = (x + k) + j = x + (k + j) = x + (j + k) = (t_k \circ t_j)(x).$$

O passo do meio usa a associatividade da soma, e o seguinte usa a comutatividade da soma de números, $k + j = j + k$. Para translações, a comutatividade entre **operações**, a pergunta de Servois, se reduz à comutatividade entre **números**, a de Euclides. Em geral, as duas perguntas são diferentes.

### Somar 1 e dobrar

Se somarmos 1 e depois dobrarmos, obtemos $2(x+1)=2x+2$. Se dobrarmos primeiro e depois somarmos 1, obtemos $2x+1$. Partindo de zero, os resultados são 2 e 1. Esse único caso serve como **contraexemplo** à afirmação de que as duas ordens sempre produzem o mesmo resultado.

### Provar e refutar não custam o mesmo

"Comutam" é uma afirmação do tipo **para todo $x$**. A negação dela é do tipo **existe $x$**:

$$\neg\big(\forall x,\ g(f(x)) = f(g(x))\big) \iff \exists x,\ g(f(x)) \neq f(g(x)).$$

Para provar que duas operações comutam, é preciso um argumento que valha para todos os inteiros, como a conta com $t_j$ e $t_k$. Testar muitos valores não basta. Para refutar, basta exibir **um** valor, como $x = 0$ acima. Os programas deste estudo usam essa assimetria: um teste por computador pode refutar a comutatividade, mas nunca prová-la sozinho.

## Propriedades da composição

A composição é **associativa**: $h \circ (g \circ f) = (h \circ g) \circ f$. Os dois lados, aplicados a $x$, dão $h(g(f(x)))$. Por isso podemos escrever $h \circ g \circ f$ sem parênteses: o que importa é a ordem das operações, e não o agrupamento.

A função **identidade** $\mathrm{id}(x) = x$ não faz nada e comuta com qualquer $f$, porque $f(\mathrm{id}(x)) = f(x) = \mathrm{id}(f(x))$.

A relação "comuta com" é **reflexiva** (toda $f$ comuta consigo mesma) e **simétrica** (se $f$ comuta com $g$, então $g$ comuta com $f$). Ela **não é transitiva**: "somar 1" comuta com $\mathrm{id}$, $\mathrm{id}$ comuta com "dobrar", e mesmo assim "somar 1" não comuta com "dobrar". Por isso não dá para deduzir que duas operações comutam passando por uma terceira. Cada par precisa ser verificado, e a nota 02 vai depender disso.

## Quem comuta com "somar 1"?

Em vez de testar uma operação de cada vez, podemos descrever **todas** as que comutam com $t_1$.

> **Teorema.** Uma função $f: \mathbb{Z} \to \mathbb{Z}$ comuta com $t_1$ se e somente se $f$ é uma translação, isto é, $f(x) = x + c$ para alguma constante $c$.

**Demonstração.** Se $f = t_c$, já vimos que translações comutam entre si.

Na outra direção, suponha $f(x + 1) = f(x) + 1$ para todo $x$ e seja $c = f(0)$. Vamos mostrar que $f(n) = n + c$ para todo inteiro $n$.

- **Para $n \ge 0$, por indução.** Para $n = 0$, vale $f(0) = c$. Se $f(n) = n + c$, então $f(n + 1) = f(n) + 1 = (n + 1) + c$.
- **Para $n < 0$.** Aplicando a hipótese em $x = n - 1$, temos $f(n) = f(n - 1) + 1$, ou seja, $f(n - 1) = f(n) - 1$. Partindo de $f(0) = c$ e descendo um passo de cada vez, obtemos $f(-1) = -1 + c$, $f(-2) = -2 + c$, e assim por diante. ∎

O teorema dá uma segunda prova de que "somar 1" e "dobrar" não comutam: dobrar não é uma translação. Ele também mostra a importância das hipóteses. Nos números reais, a função $f(x) = x + \operatorname{sen}(2\pi x)$ comuta com "somar 1" sem ser uma translação. A indução funciona porque os inteiros andam de 1 em 1.

## Exercício · Quais ordens servem?

Comece em zero. A soma 1, B soma 2 e C dobra o valor. Cada operação acontece uma vez. A deve ocorrer antes de C.

1. Escreva todas as ordens que respeitam a regra.
2. Calcule o valor final em cada uma.
3. Se o resultado esperado for 6, qual dependência você acrescentaria?
4. Sem listar as ordens, mostre que exatamente metade das $3! = 6$ ordens possíveis tem A antes de C. Quantas ordens sobram quando A e B precisam vir antes de C?
5. Use o teorema para decidir quais destas funções comutam com "somar 1": $x \mapsto x + 7$, $x \mapsto -x$ e $x \mapsto x^2$.

### Conferência

| Ordem | Passos | Valor final |
| --- | --- | --- |
| A, B, C | 0 → 1 → 3 → 6 | 6 |
| B, A, C | 0 → 2 → 3 → 6 | 6 |
| A, C, B | 0 → 1 → 2 → 4 | 4 |

Para obter 6 em todas as ordens permitidas, exija também que **B aconteça antes de C**. A e B podem trocar de lugar. C depende de ambas.

**4.** Trocar as posições de A e C em uma ordem leva cada ordem com A antes de C a exatamente uma ordem com C antes de A, e vice-versa. Essa troca é uma bijeção entre os dois grupos, então eles têm o mesmo tamanho: $6 / 2 = 3$. Quando A e B precisam vir antes de C, C fica obrigatoriamente na última posição, e sobram as $2! = 2$ ordens de A e B.

**5.** $x \mapsto x + 7$ é uma translação, então comuta. As outras duas não são translações, então não comutam. Os contraexemplos confirmam: para $x \mapsto -x$, partindo de 0, um lado dá $-(0 + 1) = -1$ e o outro dá $-0 + 1 = 1$. Para $x \mapsto x^2$, partindo de 1, um lado dá $(1 + 1)^2 = 4$ e o outro dá $1^2 + 1 = 2$.

O programa [code/01_commutativity.py](../code/01_commutativity.py) reproduz a tabela, faz as contagens e testa as funções do item 5.

## Da conta à decisão

A regra de precedência diz quais ordens são permitidas. A composição das operações diz o que cada ordem produz. No próximo capítulo, desenhamos as precedências como setas, contamos as ordens permitidas e mostramos quando a liberdade de ordem é segura.
