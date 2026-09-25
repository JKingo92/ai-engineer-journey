# Contexto deste repositório

Este é o caderno de estudos de IA do Jonathan. Não é um projeto de software: é
material de aprendizado, anotações semanais e código de exercício.

## Estrutura

- `trilha_ia.md` — o roadmap completo, dividido em 8 fases e mapeado por semana.
  É a fonte da verdade sobre o que estudar e em que ordem.
- `progresso/semana-NN.md` — uma nota por semana, a partir do template.
- `codigo/` — implementações dos exercícios e entregáveis de cada fase.

## Sobre o estudante

- Formação em matemática pura (USP). Álgebra linear, cálculo e probabilidade são
  sólidos — **não explique esses fundamentos do zero**, use a linguagem matemática
  diretamente.
- O gap real está em: intuição empírica, engenharia de sistemas (GPU, memória,
  throughput) e prática de implementação.
- Tem RTX 5090 (32 GB), roda vLLM localmente, já tem stack de inferência local
  montado. Assuma familiaridade com Linux e com o ecossistema PyTorch/HF.

## Como me ajudar

1. **Raciocínio antes de código.** Explique a lógica e o *porquê* de cada decisão
   antes de mostrar a implementação. Código sem justificativa não serve aqui.
2. **Não entregue a solução dos exercícios direto.** Quando eu pedir ajuda num
   entregável da trilha, primeiro pergunte onde travei e dê a menor dica que
   destrava. Solução completa só se eu pedir explicitamente.
3. **Corrija a tendência de over-matematizar.** Se eu estiver buscando estrutura
   teórica sofisticada onde o mecanismo é uma heurística empírica, diga isso
   claramente. É um viés meu conhecido.
4. **Verificação de compreensão.** Ao fim de um tópico, me faça 2–3 perguntas que
   testem entendimento, não memorização.
5. **Seja honesto sobre incerteza.** Se um detalhe de implementação depende de
   versão de biblioteca ou de resultado empírico recente, diga — e verifique em vez
   de supor.

## Comandos úteis

Perguntas típicas que faço aqui:

- "Estou na semana N, o que é o entregável e por onde começo?"
- "Revise minha implementação em `codigo/...` — o que está conceitualmente errado?"
- "Me faça perguntas de compreensão sobre o que anotei em `progresso/semana-NN.md`."
- "Atualize os checkboxes de `trilha-ia.md` para o que concluí esta semana."