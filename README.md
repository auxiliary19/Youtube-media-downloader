# YouTube Media Downloader CLI 🚀

A lightweight and robust command-line YouTube media downloader written in Python, powered by `yt-dlp`.

## Features
- **Download Video**: Download highest quality YouTube videos with interactive progress indicator.
- **Download Audio Only (MP3)**: Extract and convert YouTube links directly into high-quality MP3 audio files (192kbps).
- **Clean CLI**: Simple, interactive menu interface.

## Prerequisites
- Python 3.8+
- `yt-dlp` library

## Installation & Setup

1. Clone or download this repository.
2. Install dependencies:
   ```bash
   pip install yt-dlp
   ```

## Usage

Run the script from your terminal:
```bash
python downloader.py
```

Select your desired option from the menu:
1. Download full video in best quality.
2. Extract and download audio as MP3.
3. Exit.

Files will be saved automatically into a `downloads/` directory.

## License
MIT License
