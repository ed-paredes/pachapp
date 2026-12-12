# Third-party notices

The backend's own code is under the repository's MIT licence (`LICENSE`). This file lists third-party
material that is included in, or adapted into, files under `backend/`.

## Self-Correction-Human-Parsing (SCHP)

- Used in: `backend/src/ml/schp.py`
- What: the inference network definition (`AugmentCE2P`) and pre/post-processing constants, re-implemented
  in pure PyTorch.
- Source: https://github.com/GoGoDuck912/Self-Correction-Human-Parsing
- Licence: MIT, reproduced below.

```
MIT License

Copyright (c) 2020 Peike Li

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Not included in this repository

These are downloaded or cloned at runtime by setup targets and are not distributed with this code:

- SCHP checkpoints from the Hugging Face repo `zhengchong/CatVTON` (CC BY-NC-SA 4.0 there; non-commercial).
- The CatVTON code, cloned at a pinned commit by `make tryon-setup` and imported from that clone.
- Model weights fetched by `make ml-preload` and Python packages installed by `uv`, each under its own licence.
