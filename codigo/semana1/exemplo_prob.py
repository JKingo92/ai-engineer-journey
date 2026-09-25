import torch

device = torch.accelerator.current_accelerator().type if torch.accelerator.is_available() else "cpu"

z = torch.tensor([3.0, -1.0, 1.0, 0.5, 0.0, -2.0, 2.0, -1.5, 0.0, -2.5], device=device)
classes = ["T-shirt", "Trouser", "Pullover", "Dress", "Coat",
           "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]

T = 2.0
p = torch.softmax(z / T, dim=0)                      # calculado na GPU
n = 100_000
amostras = torch.multinomial(p, num_samples=n, replacement=True)   # sorteio na GPU
freq = torch.bincount(amostras, minlength=10) / n    # contagem na GPU

for c, pk, fk in zip(classes, p.tolist(), freq.tolist()):
    print(f"{c:>10}  p={pk:.3f}  freq={fk:.3f}")