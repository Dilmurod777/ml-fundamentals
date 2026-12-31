# Reading list

25 core papers in six stages, chosen for a foundation in classical ML, neural
network training, sequences and attention, generative models, reinforcement
learning and the modern LLM stack. Each stage closes with one small project on
public data. [datasets.md](datasets.md) lists the sources, sizes and licences;
[status.md](status.md) tracks each stage and its implementation.

## Stage overview

| Stage | Papers (first author, year) | Project | Data |
|---|---|---|---|
| 1. Learning from data | Geman 92, Cortes & Vapnik 95, Breiman 01, Friedman 01, Blei 03 | Logistic regression and a tree ensemble from scratch; bias-variance curves | scikit-learn tabular, synthetic |
| 2. Neural networks | Rumelhart 86, LeCun 98, Krizhevsky 12, He 16, Kingma & Ba 15 | NumPy MLP with backprop; ResNet block in PyTorch | MNIST, CIFAR-10 |
| 3. Sequences and attention | Hochreiter 97, Bahdanau 15, Vaswani 17, Devlin 19, Brown 20 | Character-level transformer from scratch | tiny Shakespeare |
| 4. Generative models | Kingma & Welling 14, Goodfellow 14, Ho 20 | VAE on MNIST; a small DDPM | MNIST, synthetic 2D |
| 5. RL and alignment | Watkins & Dayan 92, Schulman 17, Ouyang 22 | Q-learning on FrozenLake; PPO on CartPole | Gymnasium, no download |
| 6. Modern LLM stack | Kaplan 20, Hoffmann 22, Hu 21, Kwon 23 | Scaling-law fit; LoRA from scratch; KV-cache benchmark | WikiText-103, SmolLM2-135M |

## Supporting readings

Free books, notes and one blog post that cover the mechanics the projects need.

| Stage | Companion | What it supplies |
|---|---|---|
| 1 | [The Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/), ch 2, 7, 9, 10, 14 | bias-variance, model assessment, trees, boosting, unsupervised learning |
| 2 | [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) (2019); [Deep Learning](https://www.deeplearningbook.org/), ch 6 to 8 | debugging a training loop; backprop, regularization, optimization |
| 3 | [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) | a line-by-line transformer implementation |
| 4 | [Variational Inference: A Review for Statisticians](https://arxiv.org/abs/1601.00670) (Blei et al. 2017); [Understanding Diffusion Models](https://arxiv.org/abs/2208.11970) (Luo 2022) | the ELBO and variational inference; the DDPM derivation in one notation |
| 5 | [Generalized Advantage Estimation](https://arxiv.org/abs/1506.02438) (Schulman et al. 2016); [Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html), ch 3 to 6 and 13 | the advantage estimator PPO uses; MDPs, Monte Carlo, TD, policy gradients |
| 6 | [nanoGPT](https://github.com/karpathy/nanoGPT) | a small GPT training loop to compare with your own |

## Stage 1. Learning from data

Classical ML frames the questions every later stage reuses: what does
generalization cost, why do margins and ensembles work, what is a latent
variable model.

### 1.1 Geman, Bienenstock & Doursat (1992). Neural Networks and the Bias/Variance Dilemma
[PDF](https://web.mit.edu/6.435/www/Geman92.pdf) · [DOI](https://doi.org/10.1162/neco.1992.4.1.1)

Read for: why flexible (nonparametric) models pay in variance, why model bias
is unavoidable, and why representation, not the learning rule, is the hard part.
The opening sections are the tutorial. 58 pages; skim the experiments.

### 1.2 Cortes & Vapnik (1995). Support-Vector Networks
[PDF](https://link.springer.com/content/pdf/10.1007/BF00994018.pdf) · [DOI](https://doi.org/10.1007/BF00994018)

Read for: the maximum-margin idea, soft margins, the kernel trick, and why an
optimization objective can control capacity directly.

### 1.3 Breiman (2001). Random Forests
[PDF](https://www.stat.berkeley.edu/~breiman/randomforest2001.pdf) · [DOI](https://doi.org/10.1023/A:1010933404324)

Read for: bagging, feature subsampling, out-of-bag error, variable importance.
This is the canonical ensemble paper and still the default tabular baseline.

### 1.4 Friedman (2001). Greedy Function Approximation: A Gradient Boosting Machine
[PDF](https://www.cmi.ac.in/~madhavan/courses/dmml2026/literature/Friedman-Gradient-Boosting-Machine-2001.pdf) · [DOI](https://doi.org/10.1214/aos/1013203451)

Read for: boosting as steepest descent in function space, the generic gradient
boosting algorithm, and the tree-specific improvements (subsampling, shrinkage).
The paper that became XGBoost and LightGBM.

### 1.5 Blei, Ng & Jordan (2003). Latent Dirichlet Allocation
[PDF](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf) · [JMLR page](https://www.jmlr.org/papers/v3/blei03a.html)

Read for: a fully probabilistic latent-variable model, the generative story,
variational inference, and why topic models are the cleanest bridge from
classical statistics to modern representation learning.

Project: logistic regression from scratch with gradient descent and L2 on a
tabular dataset; plot train and test error against polynomial degree to see
bias and variance move. Then a decision tree and a small random forest,
compared with scikit-learn on the same split.

Data: scikit-learn's bundled `load_breast_cancer` (569 rows, 30 features) and
a synthetic polynomial. No download. [datasets.md](datasets.md) lists every
source and size.

## Stage 2. Neural networks and training

### 2.1 Rumelhart, Hinton & Williams (1986). Learning representations by back-propagating errors
[PDF (PDP chapter)](https://www.cs.utoronto.ca/~hinton/absps/pdp8.pdf) · [Nature DOI](https://doi.org/10.1038/323533a0)

Read for: backpropagation as the chain rule on a computation graph. The linked
PDF is the 46-page PDP chapter; the 4-page Nature paper is the citation in most
bibliographies. One of the two is enough.

### 2.2 LeCun, Bottou, Bengio & Haffner (1998). Gradient-Based Learning Applied to Document Recognition
[PDF](https://yann.lecun.com/exdb/publis/pdf/lecun-98.pdf) · [DOI](https://doi.org/10.1109/5.726791)

Read for: the full LeNet system, convolutional weight sharing, and the argument
that end-to-end gradient training replaces hand-built feature pipelines.

### 2.3 Krizhevsky, Sutskever & Hinton (2012). ImageNet Classification with Deep Convolutional Neural Networks
[PDF (NeurIPS)](https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf)

Read for: ReLU, dropout, data augmentation, GPU training, and the engineering
detail that made depth work at scale.

### 2.4 He, Zhang, Ren & Sun (2016). Deep Residual Learning for Image Recognition
[PDF](https://arxiv.org/pdf/1512.03385) · [arXiv:1512.03385](https://arxiv.org/abs/1512.03385)

Read for: degradation of deep networks, identity shortcuts, and why residuals
made depth practical. Bottleneck blocks matter for the FLOP count.

### 2.5 Kingma & Ba (2015). Adam: A Method for Stochastic Optimization
[PDF](https://arxiv.org/pdf/1412.6980) · [arXiv:1412.6980](https://arxiv.org/abs/1412.6980)

Read for: momentum and adaptive per-parameter step sizes. Then read the AdamW
paper (electives) for why weight decay is decoupled in practice.

Project: a 2-layer MLP in NumPy on MNIST with manual forward and backward
passes, a numerical gradient check, and Adam from the paper's update rule.
Then in PyTorch, a ResNet block on CIFAR-10 (or Fashion-MNIST) with one
ablation: SGD vs Adam, with and without dropout.

Data: MNIST through torchvision (60,000 train, 10,000 test, 28x28, about 11.6
MB compressed) for the NumPy MLP; CIFAR-10 (50,000 train, 10,000 test, 32x32
colour, 170.5 MB) for the ResNet block, with Fashion-MNIST as the lighter
option.

## Stage 3. Sequences and attention

Often familiar from NLP work. Rereading pays off for the details applications
hide: masking, objectives, scaling.

### 3.1 Hochreiter & Schmidhuber (1997). Long Short-Term Memory
[PDF (course mirror)](https://deeplearning.cs.cmu.edu/S23/document/readings/LSTM.pdf) · [DOI](https://doi.org/10.1162/neco.1997.9.8.1735)

Read for: the vanishing-gradient problem and the gated cell state. Note which
of the three gates you can derive from the error flow.

### 3.2 Bahdanau, Cho & Bengio (2015). Neural Machine Translation by Jointly Learning to Align and Translate
[PDF](https://arxiv.org/pdf/1409.0473) · [arXiv:1409.0473](https://arxiv.org/abs/1409.0473)

Read for: attention as a learned soft alignment, additive scoring, and the
encoder-decoder bottleneck it removes.

### 3.3 Vaswani et al. (2017). Attention Is All You Need
[PDF](https://arxiv.org/pdf/1706.03762) · [arXiv:1706.03762](https://arxiv.org/abs/1706.03762)

Read for: scaled dot-product attention, multi-head projections, positional
encodings, layer norm placement, and the training cost per token.

### 3.4 Devlin, Chang, Lee & Toutanova (2019). BERT
[PDF](https://arxiv.org/pdf/1810.04805) · [arXiv:1810.04805](https://arxiv.org/abs/1810.04805)

Read for: masked language modeling, next-sentence prediction, bidirectional
context, and the pretrain-then-finetune protocol.

### 3.5 Brown et al. (2020). Language Models are Few-Shot Learners
[PDF](https://arxiv.org/pdf/2005.14165) · [arXiv:2005.14165](https://arxiv.org/abs/2005.14165)

Read for: in-context learning, scaling of few-shot performance, and the
limits the authors admit (data contamination, no fine-tuning signal).

Project: a character-level transformer in PyTorch (2 layers, 4 heads, d_model
128, causal mask, learned positional embeddings) trained on tiny Shakespeare.
Sample from it. Then a 2-layer LSTM baseline at equal parameter count and a
validation-loss comparison.

Data: tiny Shakespeare (1,115,394 bytes, about 1 M characters), split 90/10
into train and validation. One raw text file, no dataset library.

## Stage 4. Generative models

### 4.1 Kingma & Welling (2014). Auto-Encoding Variational Bayes
[PDF](https://arxiv.org/pdf/1312.6114) · [arXiv:1312.6114](https://arxiv.org/abs/1312.6114)

Read for: the ELBO, the reparameterization trick, and why a variational
posterior makes sampling differentiable.

### 4.2 Goodfellow et al. (2014). Generative Adversarial Nets
[PDF](https://arxiv.org/pdf/1406.2661) · [arXiv:1406.2661](https://arxiv.org/abs/1406.2661)

Read for: the minimax objective, the optimal discriminator argument, and the
early failure modes (mode collapse, unstable training).

### 4.3 Ho, Jain & Abbeel (2020). Denoising Diffusion Probabilistic Models
[PDF](https://arxiv.org/pdf/2006.11239) · [arXiv:2006.11239](https://arxiv.org/abs/2006.11239)

Read for: the forward noising process, the reverse parameterization, the
simplified noise-prediction loss, and the unweighted variational bound.

Project: a VAE on MNIST with a small MLP encoder and decoder; report
reconstruction loss, KL, and an 8x8 sample grid. Then a tiny DDPM on 2D points
or MNIST; log the noise-prediction MSE and show samples at 1, 10, 50, and 100
denoising steps.

Data: MNIST (reuse from stage 2) for the VAE; a seeded 2D mixture generated
with NumPy for the DDPM. No download beyond MNIST.

## Stage 5. Reinforcement learning and alignment

### 5.1 Watkins & Dayan (1992). Q-Learning
[PDF](https://link.springer.com/content/pdf/10.1007/BF00992698.pdf) · [DOI](https://doi.org/10.1007/BF00992698)

Read for: temporal-difference learning, the Q update, and the convergence
argument. The clearest definition of credit assignment in an MDP.

### 5.2 Schulman, Wolski, Dhariwal, Radford & Klimov (2017). Proximal Policy Optimization Algorithms
[PDF](https://arxiv.org/pdf/1707.06347) · [arXiv:1707.06347](https://arxiv.org/abs/1707.06347)

Read for: the clipped surrogate objective, the advantage estimate, and the
practical tradeoffs against TRPO.

### 5.3 Ouyang et al. (2022). Training Language Models to Follow Instructions with Human Feedback
[PDF](https://arxiv.org/pdf/2203.02155) · [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)

Read for: SFT, the reward model, PPO against that reward, and the alignment
tax measurement. The template for everything called RLHF.

Project: tabular Q-learning on `FrozenLake-v1` (4x4 map, `is_slippery=False`);
print the learned policy and the success rate. Then PPO on `CartPole-v1` with
a small policy network; the clipped objective is implemented from the paper.
Stretch: read DPO (electives) and derive its loss from the same preference
data.

Data: Gymnasium, installed with pip, no dataset download. `FrozenLake-v1` has
16 states in the 4x4 map; `CartPole-v1` has 4 observations and 2 actions.

## Stage 6. Modern LLM stack

### 6.1 Kaplan et al. (2020). Scaling Laws for Neural Language Models
[PDF](https://arxiv.org/pdf/2001.08361) · [arXiv:2001.08361](https://arxiv.org/abs/2001.08361)

Read for: power laws in model size, data and compute; the claim that larger
models are more sample-efficient; the assumptions behind each exponent.

### 6.2 Hoffmann et al. (2022). Training Compute-Optimal Large Language Models
[PDF](https://arxiv.org/pdf/2203.15556) · [arXiv:2203.15556](https://arxiv.org/abs/2203.15556)

Read for: why parameter count and token count should scale together, what
Chinchilla changed, and how the estimates were fit.

### 6.3 Hu et al. (2021). LoRA: Low-Rank Adaptation of Large Language Models
[PDF](https://arxiv.org/pdf/2106.09685) · [arXiv:2106.09685](https://arxiv.org/abs/2106.09685)

Read for: the low-rank update hypothesis, which matrices are adapted, and
the trainable-parameter ratio. Compare with adapter layers and QLoRA.

### 6.4 Kwon et al. (2023). Efficient Memory Management for Large Language Model Serving with PagedAttention
[PDF](https://arxiv.org/pdf/2309.06180) · [arXiv:2309.06180](https://arxiv.org/abs/2309.06180)

Read for: KV-cache fragmentation, paging in fixed-size blocks, copy-on-write
sharing, and the throughput numbers behind vLLM.

Project: train 4 small transformers at fixed data and step count, varying
width only, and fit validation loss against parameter count on a log plot;
compare the slope with Kaplan's exponents. Then LoRA from scratch on
SmolLM2-135M, with trainable parameters and validation loss before and after.
Stretch: a naive KV cache and a block-paged version on a synthetic batch,
comparing peak memory and tokens/s.

Data: WikiText-103 raw (`Salesforce/wikitext`, about 301 MB of parquet) for
the scaling fit and the LoRA runs; SmolLM2-135M (`HuggingFaceTB/SmolLM2-135M`,
257 MB of safetensors) as the base model; synthetic token ids for the KV-cache
benchmark.

## Electives by interest

Classical ML
- Breiman (2001). [Statistical Modeling: The Two Cultures](https://doi.org/10.1214/ss/1009213726).
- Dempster, Laird & Rubin (1977). [Maximum Likelihood from Incomplete Data via the EM Algorithm](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x).
- Rosenblatt (1958). The Perceptron. Psychological Review 65, 386-408.
- Robertson & Zaragoza (2009). [The Probabilistic Relevance Framework: BM25 and Beyond](https://doi.org/10.1561/1500000019).

Training and architecture
- Glorot & Bengio (2010). Understanding the Difficulty of Training Deep Feedforward Neural Networks. AISTATS.
- Srivastava et al. (2014). [Dropout: A Simple Way to Prevent Neural Networks from Overfitting](https://jmlr.org/papers/v15/srivastava14a.html). JMLR 15, 1929-1958. [arXiv:1207.0580](https://arxiv.org/abs/1207.0580)
- Ioffe & Szegedy (2015). [Batch Normalization](https://arxiv.org/abs/1502.03167).
- Loshchilov & Hutter (2019). [Decoupled Weight Decay Regularization (AdamW)](https://arxiv.org/abs/1711.05101).
- Sutskever, Vinyals & Le (2014). [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215).
- Dosovitskiy et al. (2021). [An Image is Worth 16x16 Words (ViT)](https://arxiv.org/abs/2010.11929).
- Radford et al. (2021). [Learning Transferable Visual Models from Natural Language Supervision (CLIP)](https://arxiv.org/abs/2103.00020).
- Rombach et al. (2022). [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752).

RL and alignment
- Williams (1992). [Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning](https://doi.org/10.1007/BF00992696).
- Mnih et al. (2015). [Human-Level Control through Deep Reinforcement Learning (DQN)](https://doi.org/10.1038/nature14236).
- Silver et al. (2016). [Mastering the Game of Go with Deep Neural Networks and Tree Search](https://doi.org/10.1038/nature16961).
- Christiano et al. (2017). [Deep Reinforcement Learning from Human Preferences](https://arxiv.org/abs/1706.03741).
- Rafailov et al. (2023). [Direct Preference Optimization](https://arxiv.org/abs/2305.18290).

LLM systems
- Dao et al. (2022). [FlashAttention](https://arxiv.org/abs/2205.14135).
- Dettmers et al. (2023). [QLoRA](https://arxiv.org/abs/2305.14314).
- Leviathan, Kalman & Matias (2023). [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192).
- Wei et al. (2022). [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903).
- Yao et al. (2022). [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629).

Retrieval and representation
- Mikolov et al. (2013). [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781).
- Pennington, Socher & Manning (2014). GloVe. EMNLP.
- Reimers & Gurevych (2019). [Sentence-BERT](https://arxiv.org/abs/1908.10084).
- Karpukhin et al. (2020). [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906).
- Lewis et al. (2020). [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401).

Neuro-symbolic, for context
- Besold et al. (2017). [Neural-Symbolic Learning and Reasoning: A Survey and Interpretation](https://arxiv.org/abs/1711.03902).
- Manhaeve et al. (2018). [DeepProbLog](https://arxiv.org/abs/1805.10872).
- Garcez & Lamb (2020). [Neurosymbolic AI: The 3rd Wave](https://arxiv.org/abs/2012.05876).

## Textbooks (free)

- Murphy, Probabilistic Machine Learning: An Introduction (MIT Press, 2022). https://probml.github.io/pml-book/book1.html
- Sutton & Barto, Reinforcement Learning: An Introduction, 2nd ed. http://incompleteideas.net/book/the-book-2nd.html
- Goodfellow, Bengio & Courville, Deep Learning (MIT Press, 2016). https://www.deeplearningbook.org/
- Deisenroth, Faisal & Ong, Mathematics for Machine Learning. https://mml-book.github.io/
- Hastie, Tibshirani & Friedman, The Elements of Statistical Learning. https://hastie.su.domains/ElemStatLearn/
- Prince, Understanding Deep Learning (MIT Press, 2023). https://udlbook.github.io/udlbook/

## Notes

- Links checked 2027-01-01: the 25 core papers, the supporting readings and the
  electives.
- Paper PDFs are not redistributed by this repository. Links point to open
  copies or the publisher's page.
- Paper copyright belongs to the authors and publishers.
