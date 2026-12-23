import os, subprocess
from pathlib import Path
from mutagen.mp3 import MP3

MAX_BYTES = 50 * 1024 * 1024
def validate_mp3(path):
    p = Path(path)
    if p.suffix.lower() != ".mp3":
        raise ValueError("拡張子が .mp3 ではありません。")
    if p.stat().st_size > MAX_BYTES:
        raise ValueError("ファイルサイズは50MB以下にしてください。")
    try:
        audio = MP3(str(p))
        info = audio.info
        if not info or info.layer != 3 or info.version not in (1, 2):
            raise ValueError("MPEG-1/2 Layer III 形式ではありません。")
        allowed = {1: {32000,44100,48000}, 2: {16000,22050,24000}}
        if int(info.sample_rate) not in allowed.get(info.version, set()):
            raise ValueError("サンプリング周波数が対応範囲外です。")
        if not 32 <= int(info.bitrate / 1000) <= 320:
            raise ValueError("ビットレートが対応範囲外です。")
    except ValueError:
        raise
    except Exception as e:
        raise ValueError("MP3ファイルとして解析できません。") from e
    return info.length

def play_mp3(path, volume=100):
    # mpg123 -f scale supports output scaling; validate and clamp first.
    scale = max(0, min(100, int(volume)))
    if scale == 0:
        return
    subprocess.run(["mpg123", "-q", "-f", str(int(32768 * scale / 100)), str(path)],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
