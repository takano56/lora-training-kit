#!/usr/bin/env python3
"""Reference test-generation script for the iron-rule test set.

Reads the user's production prompt template from a text file, inserts one
test prompt per shot into the template's {Prompt} slot, and generates via
the local WebUI API. Run it ON the PC that hosts the WebUI.

Template file format (plain text):

    [positive]
    <the user's standard positive template, with {Prompt} where the
     test-specific prompt goes>
    [negative]
    <the user's standard negative prompt>

Usage:
    python test_generate.py <template.txt> <lora_stem> <out_dir>

Shots: one per outfit block listed in SHOTS below (edit per project),
plus a novel pose and a 2D-condition variant. Seeds are fixed so epochs
can be compared shot-for-shot.
"""
import base64
import json
import os
import sys
import urllib.request

WEBUI = "http://127.0.0.1:7860"

# Edit per project: (label, prompt chunk, seed)
SHOTS = [
    ("base", "<lora:{stem}:0.8>, <trigger>, <base outfit chunk>", 4101),
    ("novel_pose", "<lora:{stem}:0.8>, <trigger>, <base outfit chunk>, sitting", 4102),
    ("2d", "<lora:{stem}:0.8>, <trigger>, <base outfit chunk>, anime screencap", 4103),
]

SETTINGS = dict(
    steps=30, cfg_scale=5, width=1152, height=1728,
    sampler_name="Euler a", scheduler="Karras",
    # override_settings={"sd_model_checkpoint": "<production checkpoint>"},
)


def load_template(path):
    text = open(path, encoding="utf-8").read()
    pos = text.split("[negative]")[0].replace("[positive]", "").strip()
    neg = text.split("[negative]")[1].strip()
    return pos, neg


def generate(positive, negative, seed):
    payload = dict(prompt=positive, negative_prompt=negative, seed=seed, **SETTINGS)
    req = urllib.request.Request(
        WEBUI + "/sdapi/v1/txt2img",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=1200) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    template_path, stem, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out_dir, exist_ok=True)
    pos_tpl, negative = load_template(template_path)
    for label, chunk, seed in SHOTS:
        prompt = pos_tpl.replace("{Prompt}", chunk.format(stem=stem))
        res = generate(prompt, negative, seed)
        for i, img in enumerate(res.get("images", [])):
            if "," in img:
                img = img.split(",", 1)[1]
            name = f"test_{label}_{i}.png"
            with open(os.path.join(out_dir, name), "wb") as f:
                f.write(base64.b64decode(img))
            print("saved", name)
    print("done")


if __name__ == "__main__":
    main()
