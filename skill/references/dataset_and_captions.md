# Dataset construction and caption discipline

## Composition

- Official material is the core of the dataset. It defines the identity;
  everything else is a supplement.
- Supplements (fan art the user supplies, MMD renders, generated images)
  stay a clearly lower share. A working pattern: official images repeated
  to roughly 70–80% of an epoch's instances, supplements making up the
  rest. When official material is genuinely insufficient, supplements may
  rise — but the identity still comes from the official core.
- Split the dataset by outfit from the start (one subfolder per outfit,
  including an "armed / unarmed" or equivalent split when the character
  has one). Per-outfit instance counts stay visible in the project notes.
- Single-pose source sets (game sprites are the common case) are the
  main pose-fixation risk. Counter them with pose-diverse supplements
  (renders work well) rather than with more copies of the same sprite.

## Constructed variants

Some variants have no official images at all: a jacket-less version of a
uniform, a glasses-less version of a character who always wears glasses.
Construct a small subset with the WebUI's inpainting:

1. Take official images of the base outfit.
2. Mask the part to remove (jacket, glasses) and inpaint at moderate
   denoising; generate several candidates per image.
3. Inspect every candidate by eye. Reject anything with warped anatomy,
   leftover edges of the removed item, or style drift. A handful of clean
   images (even 3–5) is enough to teach the variant.
4. Caption the constructed images with the variant's tags exactly as the
   real outfit would be captioned.

Verify a constructed design against any official depiction that exists
(story CGs, anime frames) before inventing details; where the official
record is silent (for example the back of an outfit), say so in the
design note rather than guessing.

## Caption discipline

Captions decide what the LoRA learns as "the character" versus "a tag".
Rules that held up across ten adopted LoRAs:

- One unique trigger word for the character, present in every caption.
- Caption what varies; the trigger absorbs what is constant. Hair, eyes,
  and signature items belong in captions when they can change or be
  removed; if they are in every caption with the same words, they become
  inseparable from the trigger — which is correct only for traits that
  must never come off.
- Auxiliary traits (glasses, a jacket, a weapon) get their own tags and
  appear in only part of the dataset, so at generation time the tag
  controls them. If every image has glasses and every caption says
  `glasses`, the LoRA cannot produce the character without them.
- Outfit tags are complete and literal per outfit subfolder: every item
  of the outfit, every time. A missing item in captions becomes a
  sometimes-item at generation.
- Name garments by what they are, verified against official material —
  a blazer is not a vest. A wrong garment word in captions teaches the
  wrong garment.
- Supplement images carry a style tag (for example a render-style tag)
  in their captions, separate from the character's tags, so the
  supplement's look does not contaminate the identity.
- Keep a single caption style across the whole dataset (Danbooru-style
  tags for Illustrious bases). Mixed caption dialects blur the trigger.
- Record the final caption vocabulary in the design note; test prompts
  and the filed prompt reuse it verbatim.

## Sizing the run

Estimate instances per epoch from the dataset (images × repeats). Past
projects landed between roughly 500 and 800 instances per epoch and
2,300–2,900 total steps over 6–11 epochs. Treat these as sanity ranges,
not targets: dataset quality moves the result more than step count.
