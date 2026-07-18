# Mini-DDPM: A Student Implementation of Denoising Diffusion Probabilistic Models

A from-scratch PyTorch implementation of the core ideas in
**Ho, Jain & Abbeel, "Denoising Diffusion Probabilistic Models" (NeurIPS 2020)**,
simplified to train in minutes on MNIST while keeping every conceptual piece
of the original paper intact.

## What this project demonstrates
- Understanding of generative modeling via a Markov noising/denoising chain
- Implementing closed-form forward diffusion (no need to step t times)
- Building a time-conditioned U-Net from scratch
- Deriving and implementing the simplified training objective (`L_simple`)
- Implementing ancestral sampling (the reverse process)
- Visualizing progressive generation (how images go from noise → structure → detail)

## Files
```
model.py      - TinyUNet: the eps_theta(x_t, t) network
diffusion.py  - forward process, loss, sampling (the actual "diffusion model")
train.py      - training loop on MNIST
sample.py     - generate images + progressive denoising visualization
```

## Quickstart
```bash
pip install torch torchvision
python train.py --epochs 10 --batch_size 128
python sample.py --checkpoint ./outputs/ddpm_mnist.pt
```
On a free Colab GPU this trains to recognizable digit samples in under 10
minutes. On CPU, expect ~30-60 min for 10 epochs (still completes — MNIST
is small).

---

## The core idea, in plain English

1. **Forward process (destroy the image):** take a real image and add a
   little bit of Gaussian noise, repeat T times, until it's pure noise.
   Because each step just adds Gaussian noise, there's a closed-form
   shortcut to jump straight from the clean image `x0` to any noisy
   version `x_t` without simulating all the intermediate steps
   (paper Eq. 4, implemented in `diffusion.q_sample`).

2. **Reverse process (learn to undo it):** train a neural network to look
   at a noisy image `x_t` and the timestep `t`, and predict *what noise
   was added*. If the network can do that at every noise level, you can
   start from pure random noise and repeatedly subtract the predicted
   noise to "walk backwards" to a realistic image.

3. **Why predict noise instead of the clean image directly?** The paper
   shows (Section 3.2) that re-parameterizing the network to predict the
   noise `epsilon` instead of the mean of `x_{t-1}` simplifies the loss to
   a plain mean-squared-error between true and predicted noise — this is
   `L_simple` (Eq. 14), and the paper found it gives the best sample
   quality of all the parameterizations they tried (their Table 2 ablation).

4. **One network, many noise levels:** instead of training a different
   denoiser for each of the T steps, a single network is conditioned on
   `t` via a sinusoidal time embedding (the same trick as Transformer
   positional embeddings), injected into every residual block.

## Equation → code map

| Paper | Meaning | Code |
|---|---|---|
| Eq. (2) | forward step adds Gaussian noise | implicit in Eq.4 closed form |
| Eq. (4) | `q(x_t \| x0)` closed form | `GaussianDiffusion.q_sample` |
| Eq. (11) | `mu_theta` parameterized via noise predictor | `p_sample` |
| Eq. (14) | `L_simple` training objective | `GaussianDiffusion.train_loss` |
| Algorithm 1 | training loop | `train.py` main loop |
| Algorithm 2 | sampling loop | `GaussianDiffusion.sample` |
| Fig. 6 | progressive generation | `sample.py` snapshot grid |

## What was simplified vs. the original paper (and why)

| Paper (full-scale) | This project | Why simplified |
|---|---|---|
| T = 1000 timesteps | T = 300 | Fewer steps = faster training/sampling, same idea |
| 36M-114M parameter U-Net, 4-6 resolution levels, self-attention at 16x16 | ~2M parameter U-Net, 2 resolution levels, no attention | Trains on CPU/single GPU in minutes; attention adds complexity without changing the core algorithm |
| CIFAR-10 / CelebA-HQ / LSUN (32x32 to 256x256, RGB) | MNIST (28x28, grayscale) | Much faster to train and visually verify; same pipeline, swap dataset to scale up |
| Learned reverse-process variance `Sigma_theta` | Fixed `sigma_t^2 = beta_t` | Paper itself shows fixed variance works about as well and is simpler (Table 2) |
| EMA of model weights, TPU multi-device training | Plain Adam, single device | Not needed to demonstrate the algorithm |
| Progressive lossy compression / rate-distortion analysis (Section 4.3) | Omitted | Interesting theoretical extension, not needed for a working generator |

This keeps every *algorithmic* idea from the paper (closed-form forward
process, epsilon-prediction, simplified loss, time-conditioned denoising
network, ancestral sampling) while cutting only the *scale*.

## How to talk about this in an interview

- **"What problem does a diffusion model solve?"** Generating new, realistic
  data samples (images here) by learning to reverse a simple, fixed noising
  process — as opposed to GANs (adversarial training, can be unstable) or
  VAEs (single-step encode/decode, often blurrier).

- **"Why does it work?"** Each individual denoising step is small and easy
  to learn (just predict the noise added at that step), but composing
  hundreds of small, easy steps lets the model produce globally coherent,
  high-quality samples — sort of like an iterative refinement / autoregressive
  process, but over noise levels instead of pixels (the paper explicitly
  draws this connection in Section 4.3).

- **"What would you change to scale this up?"** Add self-attention blocks
  at low resolutions, more U-Net depth, larger T, EMA of weights, and a
  better noise schedule (e.g., cosine instead of linear) — all of which
  the original paper and follow-up work (e.g., "Improved DDPM") explore.

- **"What's a limitation?"** Sampling is slow — it requires T sequential
  network passes to generate one image, unlike GANs which generate in one
  forward pass. (This is exactly what later papers like DDIM address.)
