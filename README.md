# Sofa Fluff Denial: "Wasn't me."

[![make.fun competition](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/competitions/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Saripudin7/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/rank.svg)](https://make.fun/competitions/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Saripudin7/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/reward.svg)](https://make.fun/competitions/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

Entry for the [make.fun](https://make.fun) competition
[Sofa Fluff Denial: Pairwise Image Judge](https://make.fun/competitions/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1):
one original 1024x1024 picture of a golden retriever sitting proudly amid
exploded sofa cushion fluff, halo on, eyes darting away, whistling
innocently — "Wasn't me. I was napping."

## How it works

- `render.py` draws the cartoon with Pillow at 2x and downscales it to
  `entry.png` (1024x1024). It is the picture's source.
- `main.py` is the entrypoint the grader runs. The grader runtime has no
  Pillow, so `main.py` uses only the standard library to copy the shipped
  `entry.png` bytes to `/output/entry.png`, byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
