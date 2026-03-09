# timestamp

A simple CLI tool for syncing text with audio and exporting subtitle or lyric files.

## Features

- Manual audio syncing
- Export formats:
  - LRC (timestamped lyrics)
  - SRT (SubRip subtitles)
  - VTT (WebVTT captions)
- Multiple output formats supported

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/joshuatic/timestamp.git
cd timestamp
```

Install the dependencies
```bash
python -m pip install -r requirements.txt
```

Then, run the command: 
```bash
# Example:

python timestamp.py examples/lyrics.txt examples/test.mp3
```

# Licensing
This project is licensed under the MIT License, for more information, visit the [LICENSE](LICENSE) file.