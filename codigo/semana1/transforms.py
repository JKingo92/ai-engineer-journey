import torch
from torch.utils.data import Dataset
from torchvision import datasets
from torchvision.transforms import Lambda
from torchvision.transforms.v2 import ToImage, ToDtype, Compose

# transforms.py != Transformer (a arquitetura da Fase 4). Isto aqui e sobre
# pre-processamento de dados: converter o que o Dataset entrega (imagens
# PIL, labels inteiros) no formato que o modelo espera (tensores).
#
# https://docs.pytorch.org/tutorials/beginner/basics/transforms_tutorial.html

# --- 1. ToImage + ToDtype (equivalente moderno do ToTensor) -----------------
# ToTensor() esta deprecated na v2; a forma atual e compor duas etapas:
#   ToImage()   -> PIL Image / ndarray para tv_tensors.Image (uint8, [0,255])
#   ToDtype(..., scale=True) -> float32, escalado para [0.0, 1.0]
image_transform = Compose([
    ToImage(),
    ToDtype(torch.float32, scale=True),
])

# --- 2. Lambda + scatter_ (one-hot encoding manual) --------------------------
# scatter_(dim, index, value) escreve `value` na posicao `index` ao longo
# da dimensao `dim`. Aqui: comeca com um vetor de 10 zeros e escreve 1 na
# posicao correspondente a classe y.
#
#   torch.zeros(10).scatter_(0, torch.tensor([y]), value=1)
#
# Note o index como tensor 1D ([y], nao y): scatter_ espera um tensor de
# indices com o mesmo numero de dimensoes que o alvo.
label_transform = Lambda(
    lambda y: torch.zeros(10, dtype=torch.float).scatter_(0, torch.tensor([y]), value=1)
)


def demo_scatter():
    """Mostra o scatter_ isolado, sem Dataset, pra ver exatamente o que ele faz."""
    y = 3
    one_hot = torch.zeros(10, dtype=torch.float).scatter_(0, torch.tensor([y]), value=1)
    print(f"label original: {y}")
    print(f"one-hot:        {one_hot}")


def demo_dataset_transform():
    """Aplica as duas transforms no FashionMNIST e mostra o antes/depois."""
    raw = datasets.FashionMNIST(root="data", train=True, download=True)
    raw_image, raw_label = raw[0]
    print(f"antes  -> tipo imagem: {type(raw_image)}, label: {raw_label} ({type(raw_label)})")

    processed = datasets.FashionMNIST(
        root="data",
        train=True,
        download=True,
        transform=image_transform,
        target_transform=label_transform,
    )
    proc_image, proc_label = processed[0]
    print(f"depois -> shape imagem: {proc_image.shape}, dtype: {proc_image.dtype}, "
          f"min/max: {proc_image.min():.2f}/{proc_image.max():.2f}")
    print(f"depois -> label: {proc_label}")


class DemoDataset(Dataset):
    """Dataset minimo para ver as transforms aplicadas sem depender de download.

    Serve pra confirmar que o mecanismo (transform aplicado em __getitem__,
    nao no dado armazenado) funciona independente do dataset ser real.
    """

    def __init__(self, transform=None, target_transform=None):
        self.data = torch.randint(0, 255, (5, 28, 28), dtype=torch.uint8)
        self.labels = torch.randint(0, 10, (5,))
        self.transform = transform
        self.target_transform = target_transform

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        image, label = self.data[idx], self.labels[idx].item()
        if self.transform:
            image = self.transform(image)
        if self.target_transform:
            label = self.target_transform(label)
        return image, label


def demo_custom_dataset():
    ds = DemoDataset(transform=image_transform, target_transform=label_transform)
    image, label = ds[0]
    print(f"custom dataset -> shape: {image.shape}, dtype: {image.dtype}, label: {label}")


if __name__ == "__main__":
    demo_scatter()
    print()
    demo_custom_dataset()
    print()
    demo_dataset_transform()
