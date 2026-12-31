# ml-fundamentals

25 papers in six stages, one small project per stage: the classical ML, neural
network, generative, reinforcement learning and LLM-systems foundations under
applied LLM work.

- [Reading list](reading-list.md): papers, stage projects, supporting readings, electives.
- [Status](status.md): stage status and implementation notes.
- [Datasets](datasets.md): public data, sizes and licences.
- [Live page](https://dilmurod777.github.io/ml-fundamentals/): the same plan in the portfolio style.

| Stage | Papers (first author, year) | Project | Data | Status |
|---|---|---|---|---|
| 1. Learning from data | Geman 92, Cortes & Vapnik 95, Breiman 01, Friedman 01, Blei 03 | Logistic regression and a tree ensemble from scratch; bias-variance curves | scikit-learn tabular, synthetic | In progress |
| 2. Neural networks | Rumelhart 86, LeCun 98, Krizhevsky 12, He 16, Kingma & Ba 15 | NumPy MLP with backprop; ResNet block in PyTorch | MNIST, CIFAR-10 | Not started |
| 3. Sequences and attention | Hochreiter 97, Bahdanau 15, Vaswani 17, Devlin 19, Brown 20 | Character-level transformer from scratch | tiny Shakespeare | Not started |
| 4. Generative models | Kingma & Welling 14, Goodfellow 14, Ho 20 | VAE on MNIST; a small DDPM | MNIST, synthetic 2D | Not started |
| 5. RL and alignment | Watkins & Dayan 92, Schulman 17, Ouyang 22 | Q-learning on FrozenLake; PPO on CartPole | Gymnasium, no download | Not started |
| 6. Modern LLM stack | Kaplan 20, Hoffmann 22, Hu 21, Kwon 23 | Scaling-law fit; LoRA from scratch; KV-cache benchmark | WikiText-103, SmolLM2-135M | Not started |

## Why this order

- Stage 1 supplies the vocabulary every later stage assumes: generalization,
  capacity, margins, ensembles, latent variables.
- Stage 2 is the training stack behind every model that follows.
- Stage 3 is likely familiar from NLP work; reread it for the derivations.
- Stage 4 covers the generative objectives that sit beside autoregressive LMs.
- Stage 5 fills the usual gap for applied LLM engineers: MDPs, policy
  gradients, and how RLHF turns a preference signal into a policy update.
- Stage 6 explains the numbers behind serving and RAG benchmarks: KV cache,
  scaling, adapters.

## What is in here

| Path | What it is |
|---|---|
| [reading-list.md](reading-list.md) | 25 papers, why each is here, stage projects, supporting readings, electives |
| [status.md](status.md) | Stage status and implementation notes |
| [implementations/](implementations/README.md) | Stage notes, skeletons and results (stage 1 in progress) |
| [datasets.md](datasets.md) | Every dataset, size, licence and access link used by the projects |
| [Live page](https://dilmurod777.github.io/ml-fundamentals/) | Single-page version; source in `index.html` and `assets/style.css` |
| [STYLE.md](STYLE.md) | Design tokens and rules for new pages |
| `papers/` | Note on PDFs; the files are not redistributed |
| [LICENSE](LICENSE) | MIT |

Tools used by the projects: Python 3.12, NumPy, PyTorch and torchvision (stage 2),
Gymnasium (stage 5), Hugging Face `datasets` and `transformers` (stage 6).

## Sources and verification

- Checked 2027-01-01: the 25 core papers, supporting readings and electives;
  arXiv IDs match the arXiv API; journal entries point at the publisher DOI or
  the open PDF.
- Checked 2027-01-01: every dataset link, size and licence in
  [datasets.md](datasets.md).
- PDFs are not part of the repository. Paper copyright belongs to the authors
  and publishers; use the links in [reading-list.md](reading-list.md).

## License

MIT, see [LICENSE](LICENSE). Paper texts keep their own copyright.
