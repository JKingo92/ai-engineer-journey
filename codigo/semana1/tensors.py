import torch
import numpy as np

# Checking data type of tensor
data = [[1, 2],[3, 4]]
x_data = torch.tensor(data)
print(x_data)

# Using np to tensor
np_array = np.array(data)
x_np = torch.from_numpy(np_array)
print(x_np)

# Tensors de 1 a 5 dimensoes (o "shape" mostra o tamanho de cada dimensao)

# 1D - vetor. shape: [4]
t1 = torch.tensor([1, 2, 3, 4])
print(t1.shape, t1)

# 2D - matriz (linhas x colunas). shape: [2, 3]
t2 = torch.tensor([[1, 2, 3],
                    [4, 5, 6]])
print(t2.shape, t2)

# 3D - ex: imagem com canais de cor (canais x altura x largura). shape: [2, 2, 3]
t3 = torch.tensor([[[1, 2, 3], [4, 5, 6]],
                    [[7, 8, 9], [10, 11, 12]]])
print(t3.shape, t3)

# 4D - ex: batch de imagens (batch x canais x altura x largura). shape: [2, 2, 2, 3]
t4 = torch.stack([t3, t3])
print(t4.shape, t4)

# 5D - ex: batch de videos (batch x frames x canais x altura x largura). shape: [2, 2, 2, 2, 3]
t5 = torch.stack([t4, t4])
print(t5.shape, t5)

# Os mesmos exemplos como np.array (a logica de shape eh identica)
np1 = np.array([1, 2, 3, 4])
print(np1.shape, np1)

np2 = np.array([[1, 2, 3],
                 [4, 5, 6]])
print(np2.shape, np2)

np3 = np.array([[[1, 2, 3], [4, 5, 6]],
                 [[7, 8, 9], [10, 11, 12]]])
print(np3.shape, np3)

np4 = np.stack([np3, np3])
print(np4.shape, np4)

np5 = np.stack([np4, np4])
print(np5.shape, np5)