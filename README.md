# vttclean

![Animated project banner](assets/banner.svg)

Normalize WebVTT subtitles, remove styling tags and NOTE blocks, and preserve cue timing and text.

## Features
- Local processing; no network requests or uploads.
- Python standard library only.
- UTF-8 input from a file or standard input.
- Clear errors for invalid input.

## Requirements
Python 3.9+. No third-party dependencies.

## Usage
```bash
python3 main.py input-file
# or pipe input
cat input-file | python3 main.py
```

## Tests
```bash
python3 -m unittest -v
```

## License
MIT — see [LICENSE](LICENSE).
