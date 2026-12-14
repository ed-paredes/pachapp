# Third-party notices

P'achapp's own source code is MIT-licensed (see [`LICENSE`](LICENSE)). The
components below are not part of that grant: they keep their own licences.
Except where noted, they are not stored in this repository; they are installed
as dependencies, cloned outside the repo, or downloaded into the ML cache at
runtime.

Some of them are **non-commercial**. Using P'achapp with the default models is
fine for personal use, but a commercial deployment must replace or separately
license every component marked "No" below.

## Models and ML code

| Component | Used for | Licence | Commercial use | How it is used |
| --- | --- | --- | --- | --- |
| [`fashn-ai/fashn-human-parser`](https://huggingface.co/fashn-ai/fashn-human-parser) (SegFormer-B4) | Garment-only cutout | NVIDIA SegFormer source licence | No | Downloaded at runtime |
| `birefnet-general-lite` / `birefnet-general` via [rembg](https://github.com/danielgatis/rembg) | Background removal (default) | MIT | Yes | Downloaded at runtime |
| `RMBG-2.0` | Background removal (opt-in only, `PACHAPP_ML_BG_MODEL=rmbg-2.0`) | Non-commercial | No | Downloaded at runtime only when enabled |
| [`Marqo/marqo-fashionSigLIP`](https://huggingface.co/Marqo/marqo-fashionSigLIP) via open_clip | Embeddings and zero-shot tags | Apache 2.0 | Yes | Downloaded at runtime |

The rows follow `docs/specs/08-local-vision.md` and the upstream pages linked above.
Check each upstream page for the current terms before redistributing or
deploying commercially.

## Files in this repository

| Path | Licence |
| --- | --- |
| `app/assets/tryon-preview/*.webp` | Try-on previews rendered with CatVTON (CC BY-NC-SA 4.0) from Pexels photos; treated as CC BY-NC-SA 4.0 (non-commercial, share-alike). Shown only when the try-on is enabled, which it is not in this repository |

## Package dependencies

npm (`app/package.json`) and Python (`backend/pyproject.toml`) dependencies
keep their own licences, listed in each package's metadata.
