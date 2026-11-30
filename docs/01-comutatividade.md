# Quando trocar a ordem muda o resultado?

Se você desenhar duas linhas com três quadrados em cada uma, pode virar o desenho e enxergar três linhas com dois quadrados. A contagem fica igual. Em *Os Elementos*, Euclides demonstra que trocar a ordem dos fatores preserva o produto. Em 1814, Servois discutiu a troca de ordem entre **operações**. Essa segunda ideia permite fazer a mesma pergunta sobre ações que transformam um valor. [Euclides, Livro VII, prop. 16](https://mathcs.clarku.edu/~djoyce/elements/bookVII/propVII16.html) · [Servois, 1814](https://www.numdam.org/item/AMPA_1814-1815__5__93_0/)

## Duas operações sobre um estado

Neste estudo, o **estado** é um número inteiro $x$. Cada operação transforma esse número. Escrever $g(f(x))$ significa aplicar $f$ primeiro e, em seguida, aplicar $g$ ao resultado.

### Somar 1 e somar 2

Em uma ordem, obtemos $(x+1)+2=x+3$. Na outra, obtemos $(x+2)+1=x+3$. Como as duas expressões são iguais para todo $x$, as operações **comutam**.

### Somar 1 e dobrar

Se somarmos 1 e depois dobrarmos, obtemos $2(x+1)=2x+2$. Se dobrarmos primeiro e depois somarmos 1, obtemos $2x+1$. Partindo de zero, os resultados são 2 e 1. Esse único caso serve como **contraexemplo** à afirmação de que as duas ordens sempre produzem o mesmo resultado.

## Exercício · Quais ordens servem?

Comece em zero. A soma 1, B soma 2 e C dobra o valor. Cada operação acontece uma vez. A deve ocorrer antes de C.

1. Escreva todas as ordens que respeitam a regra.
2. Calcule o valor final em cada uma.
3. Se o resultado esperado for 6, qual dependência você acrescentaria?

### Conferência

| Ordem | Passos | Valor final |
| --- | --- | --- |
| A, B, C | 0 → 1 → 3 → 6 | 6 |
| B, A, C | 0 → 2 → 3 → 6 | 6 |
| A, C, B | 0 → 1 → 2 → 4 | 4 |

Para obter 6 em todas as ordens permitidas, exija também que **B aconteça antes de C**. A e B podem trocar de lugar. C depende de ambas.

## Da conta à decisão

A regra de precedência diz quais ordens são permitidas. A composição das operações diz o que cada ordem produz. No próximo capítulo, vamos desenhar as precedências como setas e usar o desenho para responder quais passos podem avançar sem esperar.
