# YouTube Media Downloader CLI 🚀

A lightweight and robust command-line YouTube media downloader written in Python, powered by `yt-dlp` and `FFmpeg`. It automatically saves downloaded media directly into your **`YouTubeDownloads`** folder on your **Desktop** (fully compatible with OneDrive Desktop).

## Features
- **Best Quality Video & Audio**: Automatically merges highest quality streams using FFmpeg.
- **Auto FFmpeg Detection**: Automatically locates FFmpeg on your Windows system (via winget or PATH).
- **Anti-Playlist Protection**: Automatically prevents accidental playlist downloads (`noplaylist=True`).
- **Convenient Output**: Saved directly to `Desktop/YouTubeDownloads`.

## Prerequisites
- Python 3.8+
- `yt-dlp` library
- `FFmpeg` (Required for merging best quality video and audio streams).

## Installation & Setup

1. Clone or download this repository:
   ```bash
   git clone https://github.com/auxiliary19/Youtube-media-downloader.git
   cd Youtube-media-downloader
   ```
2. Install dependencies:
   ```bash
   pip install yt-dlp
   ```

*(Note: Ensure FFmpeg is installed on your system / in your PATH so yt-dlp can merge video and audio streams).*

## Usage

Run the script from your terminal:
```bash
python downloader.py
```

Paste your YouTube video URL when prompted. The downloaded file will be saved automatically in:
`Desktop/YouTubeDownloads/`

## License
MIT License
