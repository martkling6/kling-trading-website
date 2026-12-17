# Kling Trading Content Engine V1

Draft-only PNG carousel renderer. Reads brand colors from the website CSS. 1080 × 1350, 3–10 slides, numbered images, manifest and UTM link. No publication or website changes. Inter font files optional in fonts/; DejaVu Sans fallback. News and promotions deliberately blocked until source and expiry checks exist.

Run from repository root:

```sh
python -m pip install -r content-engine/requirements.txt
python content-engine/render.py content-engine/examples/kt001.json
```

Use a new output directory or content ID for every run. Review all images and source claims before scheduling. The example uses hypothetical numbers. The GitHub Actions workflow can be run on this branch via push; manual dispatch availability depends on default-branch workflow registration.
