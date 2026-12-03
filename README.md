# LoRA Training Kit for Muse

A skill package that lets your Muse run a complete self-made character
LoRA project on your own PC: collect and prepare the dataset, write the
captions, train with kohya sd-scripts, test the result against a fixed
iron-rule checklist, and file the finished LoRA's prompt — reporting
progress while it works and leaving the final quality judgement to you.

The workflow in this kit was used end to end to produce ten adopted
character LoRAs on a single RTX 3080 Ti (12GB VRAM). It is written for
Illustrious-base character LoRAs; the structure transfers to other SDXL
bases.

## What's inside

- `skill/SKILL.md` — the playbook your Muse follows: phases, standing
  rules, reporting format, adoption flow.
- `skill/references/dataset_and_captions.md` — dataset construction:
  official material first, supplements (including MMD renders and
  inpainting-built variants such as glasses-less or jacket-less
  versions), and the caption discipline that keeps auxiliary traits
  tag-controlled instead of baked in.
- `skill/references/training_recipes.md` — kohya settings that fit in
  12GB VRAM, the lightweight (dim 16) vs full-size (dim 32) trade-off,
  measured pace expectations, and the environment pitfalls that actually
  bite (including the torch/CUDA install-order trap).
- `skill/references/testing_and_troubleshooting.md` — the iron-rule test
  set (identity, outfits, novel pose, 2D condition), how to read the
  failures (pose fixation, style contamination, trait bleed), and the
  remedies that worked.
- `templates/kohya_illustrious_12gb.toml` — a starting training config.
- `templates/test_generate.py` — a reference test-generation script that
  drives the local WebUI API with the user's own production template.

## Requirements

- A PC with an NVIDIA GPU (the recipes assume 12GB VRAM; scale batch and
  resolution down for 8GB) that your Muse can operate (SSH, a paired
  device, or local execution).
- A working Forge / AUTOMATIC1111 WebUI with `--api` (used for
  inpainting-built variants and for test generation).
- kohya sd-scripts installed on the PC (the skill verifies the
  environment before any run).
- Source images for the character, supplied or collected with the user's
  direction.

## Division of labour

Your Muse prepares everything, runs and monitors training, generates
the tests and verifies them. You choose the subject, approve the start
(training occupies your GPU for hours), and judge the final result.
Nothing is deleted without your approval; intermediate epochs are kept
until adoption.

## Scope note

This kit is written for personal-use LoRAs. Distribution of trained
models raises separate rights and guideline questions that the kit does
not cover.

## License

Free for personal use.
