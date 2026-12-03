# Self-made character LoRA training

Run a complete character LoRA project on the user's PC: dataset,
captions, training, iron-rule testing, adoption and prompt filing. Read
the three reference files before their phases:
`references/dataset_and_captions.md`,
`references/training_recipes.md`,
`references/testing_and_troubleshooting.md`.

## Standing rules

- Training occupies the user's PC and GPU for hours. Confirm the subject,
  the base model and the start time with the user before any run.
- The training base and the generation checkpoint are two separate
  choices. Confirm both, and verify the base from the file's metadata,
  not from a site label.
- Keep the dataset, captions and training config together in one named
  project folder per character, so a failed run can be rebuilt without
  recollecting images.
- Keep intermediate epoch files until the adoption test passes; a better
  earlier epoch is a real outcome, not clutter. Delete intermediates only
  after adoption, and report what was kept, what was deleted and the
  freed space.
- Never delete source material, datasets or non-adopted final candidates
  without the user's approval for that exact batch.
- Test generations always use the user's own production prompt template
  verbatim (their standard positive/negative, with the test prompt in
  the template's slot). Tests run under any other template do not predict
  production behaviour.
- Progress reports during training state three things every time: the
  notification time, the remaining minutes measured from the actual pace,
  and the estimated finish clock time. Measure the pace from the first
  completed steps; never guess it.
- If a launch fails on a version or environment error, stop and report
  instead of retrying the same failing launch unchanged.

## Phase 0 — Subject and design

Agree with the user: the character, the trigger word, the outfit set to
cover, and the training base (default Illustrious-XL). Record the trigger,
outfit chunks and caption style in one design note in the project folder;
every later test uses the same words.

Decide the variant strategy up front: which outfits exist in official
material, which must be constructed (inpainting) or supplemented
(renders), and which auxiliary traits (glasses, jackets, accessories)
must stay tag-controlled rather than baked in.

## Phase 1 — Dataset and captions

Follow the dataset reference. In outline: official material is the core;
supplements stay a minority share and are style-tagged separately;
constructed variants are built with the WebUI's inpainting and verified
by eye before they enter the dataset. Captions follow the caption
discipline in the reference — the single biggest quality lever in the
whole project.

## Phase 2 — Environment verification

Before the first run, verify in the training environment: CUDA is
available in torch, the torch build matches the transformers/diffusers
requirements, and the base model file loads. The recipes reference lists
the install-order trap (kohya's requirements can replace CUDA torch with
CPU torch; install CUDA torch after requirements).

## Phase 3 — Training

Use the recipes reference for settings (network dimension, learning
rate, epochs, resolution, batch) scaled to the GPU. Two sizes are
supported patterns:

- Full-size (dim 32): the default when quality is the only concern.
- Lightweight (dim 16): half the file size; in practice it matched the
  full-size version on identity and trait control in head-to-head tests,
  with equal or cleaner fine detail. When the user cares about library
  size, train the lightweight version first, test it, and train the
  full-size version only if the tests say so.

Launch the run as a managed background process on the PC (not a blocking
call), then poll at the agreed cadence and report in the standing format.

## Phase 4 — Iron-rule testing

Generate the fixed test set with `templates/test_generate.py` (adapt the
endpoint and template path): one shot per outfit, a novel pose the
dataset never shows, a seated pose, and a 2D/anime condition shot. Judge
against the checklist in the testing reference: identity, outfit
fidelity, no pose fixation, auxiliary traits under tag control, no style
contamination. Compare epochs on the same seed and template before
choosing the final one. When the face or body looks wrong, run the
two-dimensional condition test (LoRA on/off × template on/off) to
separate LoRA effects from template effects before changing anything.

## Phase 5 — Adoption and filing

Adoption is the user's decision, made on the test images. On adoption:
place the final file in the WebUI's LoRA folder under its final name,
write the prompt file (character block plus one labelled block per
outfit, auxiliary tags as standalone lines at the end rather than
duplicated blocks), file it in the user's prompt library, and clean up
intermediates per the standing rules. Keep the project folder (dataset,
captions, config) for reproducibility; archive small "insurance"
supplements (for example a face-focused set) instead of deleting them.

## Optional modules

- MMD renders as supplements: when official poses are too narrow, render
  the character's MMD model in Blender (mmd_tools) across varied poses
  and camera angles; cap the render share of the dataset and tag the
  render style separately in captions. This module needs the model files
  and Blender on the PC.
- Accessory LoRAs: the same pipeline trains accessory-only LoRAs
  (trigger on the object, datasets cropped to the object in context).
