# Iron-rule testing and troubleshooting

All tests use the user's production prompt template verbatim, their
production checkpoint, and fixed seeds per test slot, so results are
comparable across epochs and across projects.

## The fixed test set

1. **Base outfit shot** — the character's main outfit, plain background.
   Checks identity: face, hair, eyes, signature items.
2. **Each outfit shot** — one per outfit chunk, including constructed
   variants. Checks outfit fidelity and that variants do not bleed into
   each other (a jacket-less shot must show zero jacket).
3. **Novel pose** — a pose absent from the dataset (for example seated,
   when every source image stands). The pose-fixation check.
4. **Auxiliary-trait control** — the trait tag omitted and added: glasses
   off by default, on with the tag (or the reverse, per the design note).
5. **2D condition** — the same shot under the flat/anime condition the
   user actually generates with. Checks the LoRA under production style,
   not just the default look.

Adoption requires: identity faithful, every outfit faithful, novel pose
clean, traits under tag control. Anything less goes to troubleshooting,
not to the user as a finished result.

## Reading failures

- **Pose fixation** (every generation repeats the dataset's pose):
  the dataset is pose-poor, not undertrained. Remedies, in order:
  add pose-diverse supplements (renders) and retrain; raise supplement
  repeats modestly. More epochs on the same poses make it worse.
- **Outfit bleed** (parts of outfit A appear in outfit B): caption
  incompleteness — an item missing from A's captions or shared wording
  between outfits. Fix captions, not weights.
- **Trait baked in** (glasses always on): the trait was in every image
  or every caption. Construct a trait-less subset by inpainting and add
  the trait tag discipline; retrain.
- **Style contamination** (photoreal or 3D pull on an anime character):
  first run the two-dimensional check — LoRA on/off × production
  template on/off — to find whether the LoRA, the template, or the
  checkpoint is responsible. A supplement set with an unseparated style
  is the usual LoRA-side cause; a photoreal-leaning test checkpoint is
  the usual environment-side cause.
- **Face pulls older/younger than the character**: caption wording for
  face and hair is the lever; a small face-focused supplement set,
  archived as insurance, is the heavier remedy. Do not retrain blindly.
- **One stubborn artifact** (a misplaced accessory, a doubled item):
  if prompt adjustments provably cannot fix it and the user accepts it,
  record it as a known quirk in the prompt file's notes rather than
  burning more runs. Inpainting at generation time is the user's remedy.

## Epoch selection

Compare candidate epochs on the same seeds and template, side by side,
on the fixed test set. Later is not automatically better: pick the epoch
that passes all iron rules with the cleanest identity, even if it is not
the last. Keep the non-chosen final candidates until the user has lived
with the adopted one for a while; storage is cheaper than retraining.
