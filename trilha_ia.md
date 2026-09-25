# Trilha de Estudo em IA — do zero à fronteira

> Caderno de estudo pessoal. Marque os checkboxes conforme avança.
> Ritmo-base: ~25h/semana. Horizonte: ~12 meses até a fronteira.

---

## Como usar esta trilha

**Você não começa do zero — começa "de lado".** Com formação em matemática pura, aquilo que trava a maioria (álgebra linear, cálculo multivariável, probabilidade) é zona de conforto. O custo real está em três coisas que a matemática não ensina:

1. **Intuição empírica** — por que algo funciona na prática sem teorema por trás.
2. **Engenharia de sistemas** — dados, GPU, memória, throughput.
3. **Cultura de paper** — ler, reproduzir, desconfiar.

**Armadilha do perfil:** procurar estrutura sofisticada onde não existe. Boa parte do deep learning é construção empírica que simplesmente funciona (LayerNorm, conexões residuais, Adam, warmup). Otimização convexa não descreve treinamento de redes — elas são não-convexas. Regra operacional: **construa primeiro, formalize depois.**

---

## Mapa semanal

| Semanas | Fase | Foco |
| --- | --- | --- |
| 1–3 | 0 | Ferramental: Python científico + PyTorch |
| 4–6 | 1 | Ponte matemática |
| 7–11 | 2 | ML clássico |
| 12–18 | 3 | Deep learning: fundamentos |
| 19–28 | 4 | Transformers e LLMs do zero |
| 29–34 | 5 | Pós-treinamento |
| 35–42 | 6 | Sistemas: inferência, CUDA, paralelismo |
| 43–48 | 7 | AI Engineering aplicada |
| 19+ | 8 | Fronteira (em paralelo, contínuo) |

A fase 8 não espera as outras acabarem: a partir da semana 19 comece a rotina de 2 papers/semana em paralelo.

---

## Fase 0 — Ferramental (semanas 1–3)

**Por que vem primeiro:** todo o resto é mediado por código. Se você luta com broadcasting de tensores, cada exercício vira dois problemas — o conceitual e o sintático.

**Recursos**

- [PyTorch Tutorials](https://pytorch.org/tutorials/) — "Learn the Basics" e "Autograd mechanics". Ignore o resto por enquanto.
- [einops](https://einops.rocks/) — `rearrange` e `einsum` cedo. Poupa meses de confusão dimensional; a notação é próxima da indicial que você já conhece.
- [micrograd](https://github.com/karpathy/micrograd) — Karpathy. 100 linhas de autograd. Leia inteiro.

**Entregável:** MLP treinando MNIST com loop de treino escrito por você, sem `nn.Sequential`. Depois, backprop à mão para uma MLP de 2 camadas, sem autograd, validando gradientes contra o PyTorch.

- [ ] Learn the Basics + Autograd mechanics
- [ ] einops: 20 exercícios de `rearrange`
- [ ] micrograd lido e reimplementado
- [ ] MLP + backprop manual validado

---

## Fase 1 — Ponte matemática (semanas 4–6)

**Por que existe:** não é para aprender matemática, é para mapear vocabulário. O mesmo objeto tem nome diferente nos dois campos, e você precisa reconhecer seu próprio conhecimento vestido com outra roupa.

**Recursos**

- [Mathematics for Machine Learning](https://mml-book.github.io/) — Deisenroth, Faisal & Ong. Gratuito. **Só os capítulos 5 (cálculo vetorial), 7 (otimização) e 10 (PCA).** O resto é revisão.
- **Numerical Linear Algebra** — Trefethen & Bau (pago). Opcional, altíssimo retorno: condicionamento, estabilidade numérica, ponto flutuante. É isso que explica *por que* treinos divergem, por que existe gradient clipping, por que bf16 substituiu fp16.
- **All of Statistics** — Wasserman (pago). Compacto, escrito para quem já tem maturidade matemática. Estimação, máxima verossimilhança, bootstrap.

**Entregável:** nota de 2 páginas derivando cross-entropy a partir de máxima verossimilhança e explicando por que ela — e não MSE — é a loss de classificação.

- [ ] MML caps. 5, 7, 10
- [ ] Nota cross-entropy ↔ MLE
- [ ] (Opcional) Trefethen: aulas 12–15

---

## Fase 2 — ML clássico (semanas 7–11)

**Por que não pular:** generalização, viés-variância, validação honesta e vazamento de dados nascem aqui e continuam valendo para LLMs. Quem pula direto para deep learning treina modelos, mas não sabe diagnosticar um modelo ruim — e diagnóstico é metade do trabalho real.

**Recursos**

- **Hands-On Machine Learning** (3ª ed.) — Géron (pago); [notebooks](https://github.com/ageron/handson-ml3). Só a Parte I (scikit-learn); a parte de TensorFlow está datada.
- [The Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/) — Hastie, Tibshirani & Friedman. Gratuito. Referência por assunto, **não** leitura linear.
- [Probabilistic Machine Learning: An Introduction](https://probml.github.io/pml-book/book1.html) — Murphy. Gratuito. O livro certo para um matemático: ângulo probabilístico unificado, não catálogo de algoritmos.
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) — documentação com qualidade de livro-texto.

**Entregável:** projeto tabular ponta a ponta — dados sujos → feature engineering → gradient boosting → validação cruzada sem vazamento → análise de erro. O relatório escrito importa mais que a métrica.

- [ ] Géron Parte I
- [ ] Murphy: regressão linear/logística, árvores, ensembles
- [ ] Projeto tabular com relatório de análise de erro

---

## Fase 3 — Deep learning: fundamentos (semanas 12–18)

**Por que agora:** território genuinamente novo. A dificuldade não é matemática — é aceitar que muita coisa se justifica por experimento, não por demonstração.

**Recursos**

- [Practical Deep Learning for Coders](https://course.fast.ai/) — fast.ai. Gratuito. Recomendado **pelo estilo top-down**: faz você treinar antes de entender. Antídoto para o reflexo de querer teoria completa antes de rodar. Desconfortável de propósito.
- [Deep Learning: Foundations and Concepts](https://www.bishopbook.com/) — Bishop (2024). Leitura online gratuita. Substituiu o Goodfellow como livro-texto moderno; sua referência conceitual da trilha inteira.
- [Deep Learning](https://www.deeplearningbook.org/) — Goodfellow, Bengio & Courville. Gratuito, datado (2016). Vale pela Parte I e pelos capítulos de regularização e otimização.
- [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) — Karpathy. micrograd e makemore. **Digite junto, não assista.**

**Entregável:** CNN e autoencoder do zero. Depois, escreva por que batch norm ajuda — sabendo que a explicação original (*internal covariate shift*) foi contestada por trabalhos posteriores. Melhor lição possível sobre a natureza empírica da área.

- [ ] fast.ai lições 1–8
- [ ] Bishop: redes, backprop, regularização, otimização
- [ ] Zero to Hero: micrograd + makemore
- [ ] CNN e autoencoder do zero + nota sobre batch norm

---

## Fase 4 — Transformers e LLMs do zero (semanas 19–28) — o núcleo

**Por que é o centro:** separa quem usa API de quem entende o objeto. Todo o resto (pós-treino, serving, agentes) é modulação disso.

**Recursos, em ordem de execução**

1. [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) — Jay Alammar. Intuição visual.
2. [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) — Harvard NLP. O paper original com código linha a linha.
3. [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) — "Let's build GPT" e "Let's build the GPT Tokenizer".
4. [nanoGPT](https://github.com/karpathy/nanoGPT) e [build-nanogpt](https://github.com/karpathy/build-nanogpt) — reprodução do GPT-2, com vídeo acompanhando.
5. **Build a Large Language Model (From Scratch)** — Raschka (Manning, pago); [código gratuito](https://github.com/rasbt/LLMs-from-scratch). O melhor livro desta fase.
6. [CS336 — Language Modeling from Scratch](https://cs336.stanford.edu/) — Stanford (Hashimoto & Liang). Aulas no YouTube, assignments públicos. O curso mais próximo do estado da arte.
7. [nanochat](https://github.com/karpathy/nanochat) — pipeline full-stack de um clone do ChatGPT em ~8.000 linhas: tokenizer, pré-treino, midtrain em conversas, inferência com KV cache, tool use, interface web.

**Apoio:** [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/) — Jurafsky & Martin, 3ª ed., gratuito. Consulte por capítulo.

**Hardware:** a RTX 5090 (32 GB) treina modelos de ~100M–500M do zero com folga e faz LoRA em 7–8B. Para o *speedrun* do nanochat, alugue um nó 8×H100 por algumas horas (~US$100 o ciclo completo).

**Marco:** ler o repo do nanochat inteiro e justificar cada decisão de projeto = saiu do nível intermediário.

- [ ] Annotated Transformer reimplementado
- [ ] Tokenizer BPE escrito por você
- [ ] GPT-2 pequeno reproduzido (build-nanogpt)
- [ ] Livro do Raschka completo
- [ ] CS336: assignments 1 e 2
- [ ] nanochat speedrun executado + `report.md` analisado

---

## Fase 5 — Pós-treinamento (semanas 29–34)

**Por que é fase separada:** pré-treino produz um preditor de texto; o pós-treino produz um assistente. Industrialmente, é onde está boa parte do trabalho.

**Recursos**

- [Reinforcement Learning: An Introduction](http://incompleteideas.net/book/the-book-2nd.html) — Sutton & Barto. Gratuito. Caps. 1–6 e 13 (policy gradient). Não leia inteiro agora.
- [Spinning Up in Deep RL](https://spinningup.openai.com/) — OpenAI. Implementações limpas, explicação honesta de PPO.
- [The RLHF Book](https://rlhfbook.com/) — Nathan Lambert. Gratuito. Referência aberta sobre RLHF, DPO e métodos de preferência.
- [TRL](https://huggingface.co/docs/trl) — SFT, DPO e GRPO na prática.
- [HuggingFace Deep RL Course](https://huggingface.co/learn/deep-rl-course) — gratuito.

**Papers:** InstructGPT, DPO, relatórios técnicos de DeepSeek-R1 e da família Qwen (GRPO e RL para raciocínio).

**Entregável:** SFT + DPO no seu modelo pequeno (ou num aberto de 1–3B), medindo a diferença com um eval escrito por você. A medição é a parte que ensina.

- [ ] Sutton & Barto 1–6, 13
- [ ] PPO implementado (Spinning Up)
- [ ] RLHF Book completo
- [ ] SFT + DPO com eval próprio

---

## Fase 6 — Sistemas e performance (semanas 35–42)

**Por que importa:** modelo é software rodando em hardware caro. Saber *por que* seu throughput é o que é — e não apenas medi-lo — distingue engenheiro de ML de usuário de framework.

**Recursos**

- **Programming Massively Parallel Processors** (4ª ed.) — Kirk, Hwu & El Hajj (pago). O texto de CUDA.
- [GPU MODE](https://github.com/gpu-mode/lectures) — antigo CUDA MODE. Melhor material prático de kernels hoje.
- [Triton tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) — kernels de alto desempenho sem CUDA crua.
- [The Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) — paralelismo de dados, tensor, pipeline, contexto e expert, com experimentos reais.
- [How to Scale Your Model](https://jax-ml.github.io/scaling-book/) — DeepMind. Roofline, aritmética de memória e comunicação. Curto e denso.
- [vLLM docs](https://docs.vllm.ai/) — leia a documentação de arquitetura, não só a de uso.

**Papers:** FlashAttention (1 e 2), PagedAttention, Chinchilla, Mixtral / DeepSeek-V3 (MoE), GPTQ e AWQ.

**Entregável:** kernel Triton de atenção fundida comparado com a implementação nativa. Depois, reescreva sua análise de throughput do vLLM em termos de roofline — limitado por memória ou por compute? — em vez de apenas tokens/s.

- [ ] PMPP caps. 1–7
- [ ] 3 kernels em Triton, do trivial ao fundido
- [ ] Ultra-Scale Playbook completo
- [ ] How to Scale Your Model completo
- [ ] Análise roofline do próprio setup

---

## Fase 7 — AI Engineering aplicada (semanas 43–48)

**Por que vale mesmo sendo menos glamourosa:** é a camada que aparece nas vagas remotas internacionais. Contrata-se quem coloca LLM em produção com custo, latência e avaliação sob controle.

**Recursos**

- **AI Engineering** — Chip Huyen (O'Reilly, 2025). Define o vocabulário profissional atual.
- **Designing Machine Learning Systems** — Chip Huyen (2022). O par do anterior.
- **Hands-On Large Language Models** — Alammar & Grootendorst (2024).
- [HuggingFace LLM Course](https://huggingface.co/learn/llm-course) — gratuito, atualizado.
- [HuggingFace Agents Course](https://huggingface.co/learn/agents-course) — gratuito.

**Quatro focos**

1. **RAG que funciona** — chunking, reranking e *avaliação de retrieval* separada da avaliação de geração.
2. **Avaliação de LLM** — o tema mais subestimado e mais demandado. Evals determinísticos, LLM-as-judge e suas armadilhas.
3. **Observabilidade e custo** — tracing, tokens por requisição, orçamento por feature.
4. **Agentes** — tool use, planejamento, limites reais de confiabilidade.

**Entregável:** sistema em produção com suíte de eval automatizada e métricas de custo. **Um projeto com eval bem feito vale mais num portfólio internacional do que cinco demos sem medição.**

- [ ] Livro AI Engineering
- [ ] HF LLM Course + Agents Course
- [ ] Sistema RAG com eval de retrieval separado
- [ ] Dashboard de custo/latência do próprio sistema

---

## Fase 8 — Fronteira (a partir da semana 19, contínuo)

**Por que nunca "termina":** daqui em diante não existe livro-texto, existe literatura viva. O objetivo é sair do consumo e entrar na conversa.

**Recursos**

- [Transformer Circuits](https://transformer-circuits.pub/) — Anthropic. Interpretabilidade mecanicista: como circuitos internos implementam comportamentos. Área onde o rigor matemático mais rende.
- [ARENA](https://www.arena.education/) — currículo aberto, nível pesquisa, hands-on (usa TransformerLens). Dá para estudar sozinho.
- [Lil'Log](https://lilianweng.github.io/) — Lilian Weng. Costuma ser a melhor introdução a um subcampo.
- [Ahead of AI](https://magazine.sebastianraschka.com/) — Raschka. Curadoria mensal.

**Rotina**

- 2 papers/semana com notas próprias — não resumo, crítica: o que assumiram, o que não mediram.
- 1 reprodução/mês, mesmo parcial.
- Publique as notas. Blog técnico com reproduções é o portfólio mais forte para vagas internacionais.

- [ ] Rotina de papers rodando por 4 semanas seguidas
- [ ] ARENA capítulo 1 (Transformers & Mech Interp)
- [ ] Uma reprodução publicada

---

## Livros — lista consolidada

| Livro | Autor(es) | Fase | Acesso |
| --- | --- | --- | --- |
| Mathematics for Machine Learning | Deisenroth, Faisal & Ong | 1 | [Gratuito](https://mml-book.github.io/) |
| Numerical Linear Algebra | Trefethen & Bau | 1 | Pago |
| All of Statistics | Wasserman | 1 | Pago |
| Hands-On Machine Learning (3ª ed.) | Géron | 2 | Pago ([código](https://github.com/ageron/handson-ml3)) |
| The Elements of Statistical Learning | Hastie, Tibshirani & Friedman | 2 | [Gratuito](https://hastie.su.domains/ElemStatLearn/) |
| Probabilistic ML: An Introduction | Murphy | 2 | [Gratuito](https://probml.github.io/pml-book/book1.html) |
| Deep Learning: Foundations and Concepts | Bishop | 3 | [Gratuito online](https://www.bishopbook.com/) |
| Deep Learning | Goodfellow, Bengio & Courville | 3 | [Gratuito](https://www.deeplearningbook.org/) |
| Build a LLM (From Scratch) | Raschka | 4 | Pago ([código](https://github.com/rasbt/LLMs-from-scratch)) |
| Speech and Language Processing (3ª ed.) | Jurafsky & Martin | 4 | [Gratuito](https://web.stanford.edu/~jurafsky/slp3/) |
| Reinforcement Learning: An Introduction | Sutton & Barto | 5 | [Gratuito](http://incompleteideas.net/book/the-book-2nd.html) |
| The RLHF Book | Lambert | 5 | [Gratuito](https://rlhfbook.com/) |
| Programming Massively Parallel Processors | Kirk, Hwu & El Hajj | 6 | Pago |
| AI Engineering | Chip Huyen | 7 | Pago |
| Designing Machine Learning Systems | Chip Huyen | 7 | Pago |
| Hands-On Large Language Models | Alammar & Grootendorst | 7 | Pago |

Se for comprar só três: **Raschka** (fase 4), **PMPP** (fase 6) e **AI Engineering** (fase 7).

---

## Método de estudo

1. **Proporção 30/70** — 30% leitura, 70% implementação. Invertendo, a fase 4 dura dois anos em vez de dez semanas.
2. **Nunca copie código rodando.** Digite. A memória muscular do erro dimensional não se adquire lendo.
3. **Escreva ao fim de cada fase** — nota explicando o assunto para você-de-três-meses-atrás. Se não conseguir escrever, não entendeu.
4. **Timebox a teoria.** Vontade de "entender direito a base matemática disso": 90 minutos. Se não resolver, anote a dúvida e siga. Boa parte se dissolve depois de dois projetos; o que não se dissolve vira pesquisa de verdade.
5. **Rastreie o gap real.** Capítulo fácil, pule. Isto é um mapa, não um contrato.

### Armadilhas específicas deste perfil

- **Buscar teorema onde há experimento.** Adam, warmup, LayerNorm e a maioria dos truques de treino são justificados empiricamente. Aceitar isso é precisão sobre o estado da arte, não preguiça intelectual.
- **Adiar o código pela fundamentação.** O risco real de quem vem da matemática não é entender pouco, é implementar pouco.
- **Confundir elegância com relevância.** Decomposições espectrais são lindas e raramente são a explicação certa para o que uma rede está fazendo.