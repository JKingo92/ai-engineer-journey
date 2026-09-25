import torch
import time

# Exemplo: resolver um sistema linear grande (Ax = b) comparando CPU vs GPU.
# Resolver um sistema linear NxN tem custo O(N^3), entao para N grande
# a diferenca de velocidade entre CPU e GPU fica bem visivel.

torch.manual_seed(0)
n = 12000

A = torch.rand(n, n)
b = torch.rand(n, n)

# --- CPU ---
t0 = time.time()
x_cpu = torch.linalg.solve(A, b)
cpu_time = time.time() - t0
print(f"CPU: {cpu_time:.3f}s")

if torch.cuda.is_available():
    # "Aquecendo" a GPU: a primeira operacao CUDA de um processo paga um
    # custo fixo de inicializacao (contexto CUDA, compilacao de kernels).
    # Isso nao tem a ver com o tamanho do tensor, entao fazemos uma operacao
    # pequena de descarte antes de cronometrar o que interessa.
    _ = torch.rand(10, 10, device="cuda") @ torch.rand(10, 10, device="cuda")
    torch.cuda.synchronize()

    # .to("cuda") copia os dados da RAM para a memoria da GPU
    A_gpu = A.to("cuda")
    b_gpu = b.to("cuda")
    torch.cuda.synchronize()  # garante que a copia terminou antes de cronometrar

    t0 = time.time()
    x_gpu = torch.linalg.solve(A_gpu, b_gpu)
    torch.cuda.synchronize()  # GPU roda de forma assincrona: sem isso o tempo medido seria so o de "disparar" o calculo
    gpu_time = time.time() - t0
    print(f"GPU: {gpu_time:.3f}s")

    print(f"Speedup: {cpu_time / gpu_time:.1f}x mais rapido na GPU")
else:
    print("GPU (CUDA) nao disponivel nesta maquina.")
