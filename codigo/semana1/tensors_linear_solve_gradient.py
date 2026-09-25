import torch

# Sistema pequeno, para conseguirmos ver ele por extenso.
# Escolhido simetrico e "diagonal dominante" (diagonal grande em relacao
# ao resto da linha) so para o gradiente descendente convergir bem rapido
# e sem drama de instabilidade numerica.
#
#   4x +  y        = 1
#    x + 3y +  z    = 2
#         y + 2z    = 3

A = torch.tensor([[4.0, 1.0, 0.0],
                   [1.0, 3.0, 1.0],
                   [0.0, 1.0, 2.0]])
b = torch.tensor([1.0, 2.0, 3.0])

print("Sistema:")
for i in range(A.shape[0]):
    termos = " + ".join(f"{A[i, j]:.0f}*x{j}" for j in range(A.shape[1]))
    print(f"  {termos} = {b[i]:.0f}")

# --- Solucao exata (eliminacao/LU, o que vimos ser O(n^3)) ---
x_exato = torch.linalg.solve(A, b)
print(f"\nSolucao exata (torch.linalg.solve): {x_exato}")

# --- Solucao via gradiente descendente ---
# Ideia: transformar "resolver Ax=b" em "minimizar o erro ||Ax - b||^2".
# O gradiente dessa funcao de custo em relacao a x eh: 2 * A^T (Ax - b)
# Cada passo eh so uma multiplicacao matriz-vetor -> O(n^2), bem mais
# barato que os O(n^3) da eliminacao completa. O preco: precisamos repetir
# esse passo barato varias vezes ate convergir.

x = torch.zeros(3)  # chute inicial: comecamos sem saber nada, tudo zero

# CUIDADO: taxa de aprendizado grande demais faz o erro explodir em vez de
# diminuir (cada passo "ultrapassa" o vale e cai ainda mais alto do outro
# lado). O limite seguro aqui depende dos autovalores de A^T A; para esse
# sistema, taxas acima de ~0.045 divergem. Usamos uma com boa margem.
taxa_aprendizado = 0.02
n_iteracoes = 300

print("\nGradiente descendente:")
for i in range(n_iteracoes):
    residuo = A @ x - b            # o quao errado x atual esta
    gradiente = 2 * A.T @ residuo  # direcao de maior crescimento do erro
    x = x - taxa_aprendizado * gradiente  # andamos na direcao oposta (descendo)

    erro = torch.norm(residuo).item()
    if i % 30 == 0 or i == n_iteracoes - 1:
        print(f"  iteracao {i:3d} | x = {x.tolist()} | erro = {erro:.6f}")

print(f"\nSolucao aproximada (gradiente descendente): {x}")
print(f"Diferenca para a solucao exata: {torch.norm(x - x_exato).item():.8f}")
