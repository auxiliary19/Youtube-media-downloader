#!/usr/bin/env python3
"""
YouTube & Media Downloader CLI
A simple, robust command-line tool powered by yt-dlp to download YouTube videos or extract MP3 audio.
Requires ffmpeg installed on the system.
"""

import os
import sys
from yt_dlp import YoutubeDL

def progress_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '0.0%').strip()
        speed = d.get('_speed_str', 'Unknown speed').strip()
        eta = d.get('_eta_str', 'Unknown ETA').strip()
        sys.stdout.write(f"\rDownloading: {percent} | Speed: {speed} | ETA: {eta}   ")
        sys.stdout.flush()
    elif d['status'] == 'finished':
        print("\nDownload complete! Converting/Processing with FFmpeg...")

def get_output_dir():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    output_dir = os.path.join(desktop, "YouTubeDownloads")
    return output_dir

def download_video(url):
    output_dir = get_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    
    ydl_opts = {
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'progress_hooks': [progress_hook],
    }
    
    print(f"\n[INFO] Starting video download from: {url}")
    print(f"[INFO] Saving to: {output_dir}")
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\n[SUCCESS] Video saved successfully in '{output_dir}' folder.")
    except Exception as e:
        print(f"\n[ERROR] Failed to download video: {e}")

def download_audio(url):
    output_dir = get_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'progress_hooks': [progress_hook],
    }
    
    print(f"\n[INFO] Starting audio (MP3) extraction from: {url}")
    print(f"[INFO] Saving to: {output_dir}")
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\n[SUCCESS] Audio MP3 saved successfully in '{output_dir}' folder.")
    except Exception as e:
        print(f"\n[ERROR] Failed to extract audio: {e}")

def main():
    while True:
        print("\n========================================")
        print("     YOUTUBE MEDIA DOWNLOADER CLI       ")
        print("========================================")
        print("1. Download Video (Best Quality + FFmpeg)")
        print("2. Download Audio Only (MP3)")
        print("3. Keluar (Exit)")
        
        choice = input("\nPilih menu (1-3): ").strip()
        
        if choice == "1":
            url = input("Masukkan URL YouTube: ").strip()
            if url:
                download_video(url)
        elif choice == "2":
            url = input("Masukkan URL YouTube: ").strip()
            if url:
                download_audio(url)
        elif choice == "3":
            print("Terima kasih telah menggunakan YouTube Downloader!")
            break
        else:
            print("[WARNING] Pilihan tidak valid, silakan pilih 1, 2, atau 3.")

if __name__ == "__main__":
    main()
