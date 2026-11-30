# vttclean

![Animated banner](assets/banner.svg)

Normalize WebVTT subtitle files, remove styling tags and NOTE blocks, and preserve cue text and timing.

## Requirements
Python 3.9+. Standard library only.

## Run
```bash
python3 main.py captions.vtt
```
The input file is normalized in place. Keep a backup before processing originals.

## Tests
```bash
python3 -m unittest discover -s tests -v
```

MIT License.
