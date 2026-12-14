import os

TEXT = (
    "Formula: Studio e-commerce photo of [PRODUCT] in [COLOR/MATERIAL], "
    "centered on [SURFACE], label facing camera, seamless [BACKDROP] backdrop, negative space. "
    "Lighting: softbox 45° left, fill card right, soft shadow below, true color, no glare. "
    "Camera: eye-level three-quarter angle, [LENS: 85mm f/8], tack-sharp detail, level horizon. "
    "Style: [STYLE: clean premium commercial]; no hands, text, props, clutter. "
    "Swap only bracketed slots.\n"
    "Example: Amber glass serum bottle, matte black dropper, "
    "centered on pale travertine slab, label facing camera, seamless warm-white backdrop, negative space; "
    "softbox 45° left, fill card right, soft shadow, true color, no glare; "
    "eye-level three-quarter, 85mm f/8, tack-sharp label, clean premium commercial, no hands/text/props."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
