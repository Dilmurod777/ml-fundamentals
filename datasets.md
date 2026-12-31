# Datasets and compute

Every project in [reading-list.md](reading-list.md) runs on public or generated
data. No gated source, no account, no paid download. Links, sizes and licences
were checked on 2027-01-01.

| Stage | Source | Size | Licence and access | Used for |
|---|---|---|---|---|
| 1 | scikit-learn `load_breast_cancer`, `load_wine`, `load_diabetes` | 569x30, 178x13, 442x10 | bundled with scikit-learn (BSD-3-Clause); no download | logistic regression, trees, ensembles |
| 1 | synthetic polynomial | generated | your own run | bias-variance curves |
| 2 | [MNIST](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.MNIST.html) via torchvision (files at `ossci-datasets.s3.amazonaws.com/mnist/`) | 60,000 train, 10,000 test; 28x28; about 11.6 MB compressed | no explicit licence on the original page; cite LeCun et al. (1998) | NumPy MLP |
| 2 | [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz) | 50,000 train, 10,000 test; 32x32 colour; 170.5 MB | no explicit licence; research and education use; cite Krizhevsky (2009) | ResNet block |
| 2 alt | [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist) | 60,000 train, 10,000 test; 28x28; about 30 MB | MIT (dataset repository) | lighter ResNet option |
| 3 | [tiny Shakespeare](https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt) | 1,115,394 bytes (about 1.1 MB) | public-domain text; hosting repo MIT | character transformer, LSTM baseline |
| 4 | MNIST | reuse stage 2 | see above | VAE |
| 4 | 2D mixture | generated, seeded | your own run | DDPM |
| 5 | [Gymnasium `FrozenLake-v1`](https://gymnasium.farama.org/environments/toy_text/frozen_lake/) | 16 states on the 4x4 map | MIT (Gymnasium); no data file | tabular Q-learning |
| 5 | [Gymnasium `CartPole-v1`](https://gymnasium.farama.org/environments/classic_control/cart_pole/) | 4 observations, 2 actions | MIT (Gymnasium); no data file | PPO |
| 6 | [WikiText-103 raw](https://huggingface.co/datasets/Salesforce/wikitext) (`Salesforce/wikitext`) | 103M tokens; 300.8 MB of parquet | CC BY-SA 3.0 (card also lists GFDL) | scaling-law fit, LoRA runs |
| 6 | [SmolLM2-135M](https://huggingface.co/HuggingFaceTB/SmolLM2-135M) | 135M parameters; 256.6 MB safetensors | Apache-2.0 | LoRA base model |
| 6 alt | [gpt2](https://huggingface.co/openai-community/gpt2) | 124M parameters; 522.7 MB safetensors | MIT | alternative LoRA base |
| 6 alt | [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories) | 2.14M stories; about 6.3 GB | CDLA-Sharing-1.0 | larger corpus if needed |
| 6 alt | [Dolly 15k](https://huggingface.co/datasets/databricks/databricks-dolly-15k) | 15,011 rows; 12.5 MB | CC BY-SA 3.0 | instruction LoRA stretch |

Total for the required path: about 741 MB, all of it stage 2 and stage 6.
The alternatives add disk space only if chosen.

## Is the data enough?

| Stage | Verdict | Why |
|---|---|---|
| 1 | enough | bundled tabular data covers classification and regression; the bias-variance curve needs only a generated polynomial |
| 2 | enough | MNIST has fixed 60k/10k splits; CIFAR-10 has 50k/10k; both train in minutes on a 24 GB GPU and on CPU at reduced epochs |
| 3 | enough | about 1M characters is plenty for a 2-layer, 128-dim character model; a 90/10 split leaves about 100k characters for validation |
| 4 | enough | MNIST covers the VAE; a seeded 2D mixture tests the DDPM loss and sampler without a download |
| 5 | enough | the two environments ship with Gymnasium; no file to fetch |
| 6 | enough | 301 MB of text for the scaling fit and 257 MB of weights for LoRA fit on disk and in 24 GB VRAM; the small fit reproduces the method, not the published exponents |

## Fetch

Only stages 2, 3 and 6 need a download. Each library fetches its own data with
a checksum; the raw URLs above are there when you want the files directly.

```bash
# stage 2 (torchvision downloads on first use)
python -c "from torchvision.datasets import MNIST; MNIST(root='data', train=True, download=True)"

# stage 3
curl -L https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt -o tinyshakespeare.txt

# stage 6
python -c "from datasets import load_dataset; load_dataset('Salesforce/wikitext', 'wikitext-103-raw-v1')"
```

No project has been run yet in this repository; the verdict above is from the
dataset coverage, file sizes and known train/test splits, not from a training
run. Stage projects are described in [reading-list.md](reading-list.md) and
tracked in [status.md](status.md).
