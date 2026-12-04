# Concorrência, da comutatividade aos sistemas distribuídos

**Quando podemos trocar a ordem de duas operações?** A pergunta orienta este estudo de matemática aplicada à computação. O percurso começa pela composição de operações e avança até as decisões de coordenação em sistemas concorrentes e distribuídos.

## Comece aqui

[01 · Quando trocar a ordem muda o resultado?](docs/01-comutatividade.md) define composição e comutação, prova quais funções comutam com "somar 1" e termina com um exercício que dá para resolver no papel.

[02 · Quais passos podem avançar sem esperar?](docs/02-dependencias.md) transforma as regras de precedência em setas, encontra as ordens permitidas e mostra quando a liberdade de ordem é segura.

[03 · Por que `x = x + 1` não é uma operação só?](docs/03-intercalacoes.md) divide uma atribuição em leitura, cálculo e escrita, conta as intercalações possíveis e mostra a atualização perdida.

## Caminho de estudo

A próxima nota agrupa as intercalações que só diferem pela troca de passos que comutam, para reduzir o trabalho de verificar um programa concorrente. Essa ideia leva à sobreposição de cálculo e entrada/saída nas primeiras máquinas, ao escalonamento em sistemas operacionais e à coordenação de operações sobre estado compartilhado. Nos estudos distribuídos, a pergunta reaparece na forma de causalidade, consenso e mesclagem entre réplicas.

Cada nota parte de um exemplo pequeno, declara suas hipóteses e mostra qual decisão o raciocínio sustenta. As notas registram as fontes para que o leitor possa aprofundar cada assunto.

- [Roteiro](docs/roteiro.md): as 14 etapas, da comutatividade à verificação formal, com o código previsto para cada uma.
- [Referências](docs/referencias.md): livros e artigos originais organizados por etapa.
- [`code/`](code/): programas que reproduzem os exemplos das notas. Execute, por exemplo, `python3 code/01_commutativity.py`.
