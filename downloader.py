#!/usr/bin/env python3
"""
YouTube Media Downloader CLI (Auto-FFMPEG & Desktop Downloads)
A robust command-line YouTube downloader powered by yt-dlp.
"""

import os
import sys
import shutil

try:
    from yt_dlp import YoutubeDL
except ImportError:
    print("Menginstal yt-dlp secara otomatis...")
    os.system(f"{sys.executable} -m pip install yt-dlp")
    from yt_dlp import YoutubeDL

def find_ffmpeg():
    if shutil.which("ffmpeg"):
        return None
    winget_path = os.path.expanduser(r"~\AppData\Local\Microsoft\WinGet\Packages")
    if os.path.exists(winget_path):
        for root, dirs, files in os.walk(winget_path):
            if "ffmpeg.exe" in files:
                return root
    return None

def get_desktop_dir():
    user_home = os.path.expanduser("~")
    onedrive_desktop = os.path.join(user_home, "OneDrive", "Desktop")
    if os.path.exists(onedrive_desktop):
        return onedrive_desktop
    return os.path.join(user_home, "Desktop")

def main():
    print("========================================")
    print("     YOUTUBE DOWNLOADER (AUTO-FFMPEG)   ")
    print("========================================")
    
    ffmpeg_loc = find_ffmpeg()
    if ffmpeg_loc:
        print(f"[INFO] FFmpeg terdeteksi di: {ffmpeg_loc}")
        os.environ["PATH"] += os.pathsep + ffmpeg_loc
    else:
        print("[INFO] Menggunakan FFmpeg dari system PATH.")
    
    url = input("\nMasukkan URL YouTube: ").strip()
    if not url:
        print("[WARNING] URL tidak boleh kosong!")
        return
    
    desktop = get_desktop_dir()
    output_dir = os.path.join(desktop, "YouTubeDownloads")
    os.makedirs(output_dir, exist_ok=True)
    
    ydl_opts = {
        'noplaylist': True,
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
    }
    
    print(f"\n[INFO] Mendownload video kualitas terbaik...")
    print(f"[INFO] Lokasi penyimpanan: {output_dir}\n")
    
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\n[SUKSES] Download selesai! File tersimpan di folder:\n{output_dir}")
    except Exception as e:
        print(f"\n[ERROR] Gagal mendownload: {e}")

if __name__ == "__main__":
    main()
