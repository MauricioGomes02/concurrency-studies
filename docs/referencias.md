# Referências para leitura

As referências estão organizadas pela etapa do [roteiro](roteiro.md) em que aparecem. Os itens marcados com **(grátis)** têm versão oficial disponível na internet.

## Livros que acompanham a trilha inteira

- **Maurice Herlihy, Nir Shavit, Victor Luchangco, Michael Spear.** *The Art of Multiprocessor Programming*. 2ª ed., Morgan Kaufmann, 2020. Do problema de exclusão mútua à hierarquia de consenso e às estruturas lock-free. É a principal referência para as notas 05 a 08.
- **Martin Kleppmann.** *Designing Data-Intensive Applications*. O'Reilly, 2017. Replicação, transações, consistência e consenso, sempre do ponto de vista de quem constrói sistemas. Referência para as notas 07 e 09 a 13.
- **Remzi H. Arpaci-Dusseau, Andrea C. Arpaci-Dusseau.** *Operating Systems: Three Easy Pieces*. A parte *Concurrency* é introdutória e direta. **(grátis)** <https://pages.cs.wisc.edu/~remzi/OSTEP/>
- **Nancy Lynch.** *Distributed Algorithms*. Morgan Kaufmann, 1996. Tratamento matemático rigoroso de exclusão mútua, consenso e impossibilidades.
- **Christian Cachin, Rachid Guerraoui, Luís Rodrigues.** *Introduction to Reliable and Secure Distributed Programming*. 2ª ed., Springer, 2011. Abstrações de comunicação e consenso, com algoritmos em pseudocódigo.

## 01 · Comutatividade

- **Euclides.** *Os Elementos*, Livro VII, proposição 16. **(grátis)** <https://mathcs.clarku.edu/~djoyce/elements/bookVII/propVII16.html>
- **F.-J. Servois.** "Essai sur un nouveau mode d'exposition des principes du calcul différentiel". *Annales de Mathématiques Pures et Appliquées*, 5, 1814. **(grátis)** <https://www.numdam.org/item/AMPA_1814-1815__5__93_0/>

## 02 · Dependências como setas

- **B. A. Davey, H. A. Priestley.** *Introduction to Lattices and Order*. 2ª ed., Cambridge University Press, 2002. Ordens parciais nos capítulos iniciais e reticulados mais adiante, que voltam na nota 13.
- **A. B. Kahn.** "Topological sorting of large networks". *Communications of the ACM*, 5(11), 1962.
- **D. G. Malcolm, J. H. Roseboom, C. E. Clark, W. Fazar.** "Application of a technique for research and development program evaluation". *Operations Research*, 7(5), 1959. O artigo do PERT.
- **James E. Kelley, Morgan R. Walker.** "Critical-path planning and scheduling". *Eastern Joint Computer Conference*, 1959. O artigo do CPM.
- **R. P. Dilworth.** "A decomposition theorem for partially ordered sets". *Annals of Mathematics*, 51(1), 1950. A largura e a cobertura por cadeias.
- **L. Mirsky.** "A dual of Dilworth's decomposition theorem". *The American Mathematical Monthly*, 78(8), 1971. A altura e a partição em anticadeias, que são as ondas.
- **Donald E. Knuth.** *The Art of Computer Programming*, vol. 1, seção 2.2.3, "Topological sorting". Addison-Wesley.

## 03 · Intercalações e atomicidade

- **A. J. Bernstein.** "Analysis of programs for parallel processing". *IEEE Transactions on Electronic Computers*, EC-15(5), 1966. As condições de leitura e escrita que decidem quando dois passos comutam.
- **Nancy G. Leveson, Clark S. Turner.** "An investigation of the Therac-25 accidents". *IEEE Computer*, 26(7), 1993. O caso real que abre a nota 03.
- **Allen B. Downey.** *The Little Book of Semaphores*. Muitos quebra-cabeças de sincronização, com o raciocínio por intercalações. **(grátis)** <https://greenteapress.com/wp/semaphores/>
- **Paul E. McKenney.** *Is Parallel Programming Hard, And, If So, What Can You Do About It?* Referência profunda sobre o hardware e o custo da sincronização. **(grátis)** <https://kernel.org/pub/linux/kernel/people/paulmck/perfbook/perfbook.html>

## 04 · Independência e traços

- **Antoni Mazurkiewicz.** "Concurrent program schemes and their interpretations". Relatório DAIMI PB-78, Universidade de Aarhus, 1977. Formaliza a ideia de que ações independentes comutam.
- **Volker Diekert, Grzegorz Rozenberg (orgs.).** *The Book of Traces*. World Scientific, 1995.
- **Patrice Godefroid.** *Partial-Order Methods for the Verification of Concurrent Systems*. LNCS 1032, Springer, 1996. Usa a comutação para reduzir o número de intercalações a verificar.

## 05 · Exclusão mútua

- **Edsger W. Dijkstra.** "Solution of a problem in concurrent programming control". *Communications of the ACM*, 8(9), 1965.
- **Leslie Lamport.** "A new solution of Dijkstra's concurrent programming problem". *Communications of the ACM*, 17(8), 1974. O algoritmo da padaria.
- **Gary L. Peterson.** "Myths about the mutual exclusion problem". *Information Processing Letters*, 12(3), 1981.
- **Bowen Alpern, Fred B. Schneider.** "Defining liveness". *Information Processing Letters*, 21(4), 1985. A separação formal entre *safety* e *liveness*.
- **C. A. R. Hoare.** *Communicating Sequential Processes*. Prentice Hall, 1985. **(grátis)** <http://www.usingcsp.com/>

## 06 · Deadlock

- **E. G. Coffman, M. J. Elphick, A. Shoshani.** "System deadlocks". *ACM Computing Surveys*, 3(2), 1971.

## 07 · Correção de objetos concorrentes

- **Leslie Lamport.** "How to make a multiprocessor computer that correctly executes multiprocess programs". *IEEE Transactions on Computers*, C-28(9), 1979. Define consistência sequencial.
- **Christos H. Papadimitriou.** "The serializability of concurrent database updates". *Journal of the ACM*, 26(4), 1979.
- **Philip A. Bernstein, Vassos Hadzilacos, Nathan Goodman.** *Concurrency Control and Recovery in Database Systems*. Addison-Wesley, 1987. **(grátis)** disponível no site da Microsoft Research.
- **Maurice Herlihy, Jeannette Wing.** "Linearizability: a correctness condition for concurrent objects". *ACM TOPLAS*, 12(3), 1990.

## 08 · Sem locks

- **Maurice Herlihy.** "Wait-free synchronization". *ACM TOPLAS*, 13(1), 1991. A hierarquia de consenso.
- **Mara Bos.** *Rust Atomics and Locks*. O'Reilly, 2023. Atômicos, ordenação de memória e construção de locks. **(grátis)** <https://marabos.nl/atomics/>
- **Brian Goetz et al.** *Java Concurrency in Practice*. Addison-Wesley, 2006.

## 09 · Tempo sem relógio global

- **Leslie Lamport.** "Time, clocks, and the ordering of events in a distributed system". *Communications of the ACM*, 21(7), 1978.
- **Colin J. Fidge.** "Timestamps in message-passing systems that preserve the partial ordering". *Proceedings of the 11th Australian Computer Science Conference*, 1988.
- **Friedemann Mattern.** "Virtual time and global states of distributed systems". *Parallel and Distributed Algorithms*, 1989.

## 10 · Impossibilidades

- **E. A. Akkoyunlu, K. Ekanadham, R. V. Huber.** "Some constraints and tradeoffs in the design of network communications". *SOSP*, 1975. Primeira formulação do problema dos Dois Generais.
- **Michael J. Fischer, Nancy A. Lynch, Michael S. Paterson.** "Impossibility of distributed consensus with one faulty process". *Journal of the ACM*, 32(2), 1985.
- **Seth Gilbert, Nancy Lynch.** "Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services". *ACM SIGACT News*, 33(2), 2002.

## 11 · Idempotência e retentativas

- **Pat Helland.** "Idempotence is not a medical condition". *ACM Queue*, 10(4), 2012. **(grátis)** <https://queue.acm.org/detail.cfm?id=2187821>
- Kleppmann, *Designing Data-Intensive Applications*, capítulos sobre processamento de fluxos e semântica *exactly-once*.
- Davey & Priestley, capítulo sobre operadores de fecho, que são exatamente as funções monótonas, extensivas e idempotentes.

## 12 · Consenso

- **Leslie Lamport.** "The part-time parliament". *ACM Transactions on Computer Systems*, 16(2), 1998.
- **Leslie Lamport.** "Paxos made simple". *ACM SIGACT News*, 32(4), 2001. **(grátis)** no site de Lamport.
- **Diego Ongaro, John Ousterhout.** "In search of an understandable consensus algorithm". *USENIX ATC*, 2014. O artigo do Raft. **(grátis)** <https://raft.github.io/>

## 13 · Convergência sem coordenação

- **Marc Shapiro, Nuno Preguiça, Carlos Baquero, Marek Zawirski.** "Conflict-free replicated data types". *SSS*, LNCS 6976, 2011. O relatório técnico INRIA RR-7506 do mesmo ano traz o catálogo completo.
- **Joseph M. Hellerstein.** "The declarative imperative". *ACM SIGMOD Record*, 39(1), 2010. Origem da conjectura CALM.
- **Joseph M. Hellerstein, Peter Alvaro.** "Keeping CALM: when distributed consistency is easy". *Communications of the ACM*, 63(9), 2020.

## 14 · Verificar em vez de confiar

- **Amir Pnueli.** "The temporal logic of programs". *FOCS*, 1977.
- **Leslie Lamport.** "The temporal logic of actions". *ACM TOPLAS*, 16(3), 1994.
- **Leslie Lamport.** *Specifying Systems*. Addison-Wesley, 2002. **(grátis)** no site de Lamport.
- **Hillel Wayne.** *Practical TLA+*. Apress, 2018. Introdução mais prática.
