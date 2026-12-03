# Concorrência, da comutatividade aos sistemas distribuídos

**Quando podemos trocar a ordem de duas operações?** A pergunta orienta este estudo de matemática aplicada à computação. O percurso começa pela composição de operações e avança até as decisões de coordenação em sistemas concorrentes e distribuídos.

## Comece aqui

[01 · Quando trocar a ordem muda o resultado?](docs/01-comutatividade.md) reúne o contexto histórico, duas demonstrações e um exercício que dá para resolver no papel.

[02 · Quais passos podem avançar sem esperar?](docs/02-dependencias.md) transforma as regras de precedência em setas, encontra as ordens permitidas e mostra quando a liberdade de ordem é segura.

## Caminho de estudo

A próxima nota abre um passo como `x = x + 1` em leitura, cálculo e escrita e mostra o que acontece quando dois desses passos se intercalam. Essa ideia leva à sobreposição de cálculo e entrada/saída nas primeiras máquinas, ao escalonamento em sistemas operacionais e à coordenação de operações sobre estado compartilhado. Nos estudos distribuídos, a pergunta reaparece na forma de causalidade, consenso e mesclagem entre réplicas.

Cada nota parte de um exemplo pequeno, declara suas hipóteses e mostra qual decisão o raciocínio sustenta. As notas registram as fontes para que o leitor possa aprofundar cada assunto.

- [Roteiro](docs/roteiro.md): as 14 etapas, da comutatividade à verificação formal, com o código previsto para cada uma.
- [Referências](docs/referencias.md): livros e artigos originais organizados por etapa.
- [`code/`](code/): programas que reproduzem os exemplos das notas. Execute, por exemplo, `python3 code/01_commutativity.py`.
