# Training recipes (kohya sd-scripts, Illustrious base, 12GB VRAM)

Starting points, verified on an RTX 3080 Ti 12GB. Scale down batch size
and resolution first when VRAM is smaller; scale steps with dataset size,
not with ambition.

## Core settings

- Base: Illustrious-XL v0.1 (verify from file metadata).
- Network: dim 32 / alpha 16 (full-size) or dim 16 / alpha 8
  (lightweight). Lightweight files come out at roughly half the size
  (~114MB vs ~228MB at these settings) and, in head-to-head iron-rule
  tests, matched the full-size version on identity and tag control.
- Learning rate: 1e-4 (UNet), text encoder 5e-5 or frozen for small
  datasets; cosine or constant-with-warmup both worked.
- Resolution: 1024 with bucketing enabled; min/max bucket resolutions
  bracketing the source material.
- Batch size: 2 at 1024 on 12GB, gradient accumulation as needed.
- Epochs: 6–11, saving every epoch for the epoch comparison test.
- Optimizer: AdamW 8-bit; mixed precision bf16; gradient checkpointing
  on; cache latents and text-encoder outputs where the VRAM allows.
- Seed: fixed and recorded in the config, so runs are comparable.

`templates/kohya_illustrious_12gb.toml` carries these as a starting
config; adapt paths and dataset numbers per project.

## Pace and reporting

On a 3080 Ti the observed pace is roughly 2 seconds per step
(~30 steps/minute) at the settings above, so a 2,800-step run takes
about 90 minutes. Measure the real pace from the first completed steps
of each run and base the finish estimate on the measurement. Report at
the agreed cadence (15 minutes is a good default) with: notification
time, remaining minutes, estimated finish clock time, epoch/step and the
current loss.

Run training as a managed background process on the PC (Task Scheduler
or a process host) and poll it. Long foreground remote calls die under
load and take the run's reporting with them.

## Environment pitfalls (all observed in practice)

- kohya's `requirements.txt` install can replace CUDA torch with a CPU
  build. Install (or reinstall) the CUDA torch build **after**
  requirements, then verify `torch.cuda.is_available()` inside the exact
  venv that will train — before the run, not after a failed one.
- Version drift between torch / transformers / diffusers breaks launches
  with opaque errors. Record the working combination in the project
  folder when a run succeeds.
- Two GPU-heavy apps share the same VRAM: never run a second WebUI (for
  example an Anima install) while training or testing.
- A training base and a generation checkpoint are different files with
  different jobs. A photoreal-leaning checkpoint used for *testing* can
  make a good LoRA look contaminated; test on the user's production
  checkpoint. Symmetrically, a base that pulls photoreal makes a poor
  training base for an anime character even if it is fashionable.
- Keep the WebUI stopped or idle during training if VRAM is tight;
  inpainting for dataset construction happens before the run, not during.
