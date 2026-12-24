import os, json, secrets, threading, time
from pathlib import Path
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_from_directory, abort
from werkzeug.utils import secure_filename
from device.auth import AuthManager
from device.config import read_ini, write_sections
from device.logging_store import LogStore
from device.state import DeviceState
from device.scheduler import Scheduler
from device.audio import validate_mp3, play_mp3

BASE = Path(__file__).resolve().parent
DATA = Path(os.getenv("CHIME_DATA_DIR", BASE / "instance"))
AUDIO = Path(os.getenv("CHIME_AUDIO_DIR", DATA / "audio"))
NET_INI = os.getenv("CHIME_NETWORK_INI", str(DATA / "network.ini"))
LOGIN_INI = os.getenv("CHIME_LOGIN_INI", str(DATA / "login.ini"))
DATA.mkdir(parents=True, exist_ok=True); AUDIO.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.secret_key = os.getenv("CHIME_SECRET_KEY", secrets.token_hex(32))
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024
app.jinja_env.globals.update(enumerate=enumerate)
auth = AuthManager(LOGIN_INI)
logs = LogStore(500)
state = DeviceState()
scheduler = Scheduler(DATA, AUDIO, state, logs)
scheduler.start()

def logged_in():
    return (
        bool(session.get("user"))
        and session.get("auth_version") == auth.session_version
    )
def require_login():
    if not logged_in(): return redirect(url_for("login"))
    if auth.must_change and request.endpoint not in ("password", "logout", "static"):
        return redirect(url_for("password"))
    return None

@app.before_request
def guard():
    if request.endpoint in ("login", "static"): return
    result = require_login()
    if result: return result

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        if auth.verify(request.form.get("username",""), request.form.get("password","")):
            session.clear()
            session["user"] = auth.username
            session["auth_version"] = auth.session_version
            return redirect(url_for("password" if auth.must_change else "index"))
        flash("ユーザー名またはパスワードが違います。", "error")
    return render_template("login.html")

@app.post("/logout")
def logout():
    session.clear(); return redirect(url_for("login"))

@app.route("/password", methods=["GET","POST"])
def password():
    if not logged_in(): return redirect(url_for("login"))
    if request.method == "POST":
        try:
            auth.change(request.form["current"], request.form["username"], request.form["new_password"])
            session.clear(); flash("変更しました。新しい認証情報でログインしてください。", "success")
            return redirect(url_for("login"))
        except (ValueError, KeyError) as e: flash(str(e), "error")
    return render_template("password.html")

@app.route("/")
def index():
    snap = state.snapshot()
    net = read_ini(NET_INI, "Network", {"hostname":"chime-device","ip_mode":"dhcp","ssid":""})
    return render_template("index.html", state=snap, net=net, reservations=scheduler.load()[:5], logs=logs.all()[:8])

@app.route("/reservations", methods=["GET","POST"])
def reservations():
    items = scheduler.load()
    if request.method == "POST":
        try:
            if len(items) >= 50: raise ValueError("予約は最大50件です。")
            name=request.form["name"].strip(); tm=request.form["time"]; audio=request.form["audio"]
            if not name: raise ValueError("予約名を入力してください。")
            datetime.strptime(tm,"%H:%M:%S")
            if not (AUDIO / audio).is_file(): raise ValueError("音声ファイルがありません。")
            repeat=request.form["repeat"]
            r={"id":max([int(x["id"]) for x in items],default=0)+1,"name":name,"time":tm,"audio":audio,
               "repeat":repeat,"date":request.form.get("date",""),"weekdays":[int(x) for x in request.form.getlist("weekdays")],
               "start_date":request.form.get("start_date",""),"end_date":request.form.get("end_date",""),
               "volume":max(0,min(100,int(request.form.get("volume",100)))),"enabled":True}
            items.append(r); scheduler.save(items); logs.add("reservation",f"予約登録: {name}")
            flash("予約を登録しました。","success")
        except Exception as e: flash(f"登録できません: {e}","error")
        return redirect(url_for("reservations"))
    return render_template("reservations.html", items=items, audio_files=sorted(p.name for p in AUDIO.glob("*.mp3")))

@app.post("/reservations/<int:rid>/delete")
def reservation_delete(rid):
    items=scheduler.load(); items=[x for x in items if int(x["id"])!=rid]; scheduler.save(items)
    logs.add("reservation",f"予約削除: {rid}"); return redirect(url_for("reservations"))

@app.post("/reservations/<int:rid>/toggle")
def reservation_toggle(rid):
    items=scheduler.load()
    for x in items:
        if int(x["id"])==rid: x["enabled"]=not x.get("enabled",True)
    scheduler.save(items); return redirect(url_for("reservations"))

@app.route("/audio", methods=["GET","POST"])
def audio():
    if request.method=="POST":
        f=request.files.get("file")
        try:
            if not f or not f.filename: raise ValueError("ファイルを選択してください。")
            name=secure_filename(f.filename)
            if not name.lower().endswith(".mp3"): raise ValueError("拡張子は.mp3にしてください。")
            target=AUDIO/name
            if target.exists(): raise ValueError("同名ファイルが存在します。")
            f.save(target)
            try: duration=validate_mp3(target)
            except Exception:
                target.unlink(missing_ok=True); raise
            logs.add("audio",f"音声登録: {name}"); flash(f"アップロードしました（約{duration:.1f}秒）。","success")
        except Exception as e: flash(f"アップロード失敗: {e}","error")
        return redirect(url_for("audio"))
    items=[]
    for p in sorted(AUDIO.glob("*.mp3")):
        try: duration=validate_mp3(p)
        except Exception: duration=0
        items.append({"name":p.name,"size":p.stat().st_size,"duration":duration})
    return render_template("audio.html", items=items, reservations=scheduler.load())

@app.post("/audio/<path:name>/delete")
def audio_delete(name):
    if any(x.get("audio")==name for x in scheduler.load()):
        flash("予約で使用中の音声は削除できません。","error")
    else:
        p=AUDIO/name
        if p.is_file(): p.unlink(); logs.add("audio",f"音声削除: {name}")
    return redirect(url_for("audio"))

@app.post("/audio/<path:name>/play")
def audio_play(name):
    try: play_mp3(AUDIO/name, state.master_volume); logs.add("playback",f"試聴: {name}")
    except Exception as e: logs.add("playback",f"試聴失敗: {e}"); flash(f"試聴できません: {e}","error")
    return redirect(url_for("audio"))

@app.route("/settings", methods=["GET","POST"])
def settings():
    d=read_ini(NET_INI,"Network",{"hostname":"chime-device","ssid":"","wifi_password":"","ip_mode":"dhcp","ip_address":"","subnet_mask":"","gateway":"","dns_servers":"","snmp_community":"public","snmp_allowed_range":"127.0.0.1/32"})
    if request.method=="POST":
        try:
            interval=int(request.form["interval"])
            if interval not in [2**x for x in range(6,16)]: raise ValueError("NTP間隔は64〜32768秒の2のべき乗です。")
            host=request.form["hostname"].strip()
            import re
            if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?",host): raise ValueError("機器名の形式が正しくありません。")
            d.update({"hostname":host,"ssid":request.form.get("ssid",""),"ip_mode":request.form["ip_mode"],
                "ip_address":request.form.get("ip_address",""),"subnet_mask":request.form.get("subnet_mask",""),
                "gateway":request.form.get("gateway",""),"dns_servers":request.form.get("dns_servers",""),
                "snmp_community":request.form.get("snmp_community",""),"snmp_allowed_range":request.form.get("snmp_allowed_range","")})
            if request.form.get("wifi_password"): d["wifi_password"]=request.form["wifi_password"]
            write_sections(NET_INI,{"Network":d,"NTP":{"servers":request.form.get("ntp_servers",""),"interval":interval}})
            state.master_volume=max(0,min(100,int(request.form.get("master_volume",100))))
            logs.add("config","ネットワーク／NTP設定を保存しました（OSへの反映は未接続）。")
            flash("設定ファイルへ保存しました。ネットワーク設定のOS反映は未接続です。","success")
            return redirect(url_for("settings"))
        except Exception as e: flash(f"保存失敗: {e}","error")
    ntp=read_ini(NET_INI,"NTP",{"servers":"ntp.nict.jp","interval":"64"})
    return render_template("settings.html",d=d,ntp=ntp,volume=state.master_volume)

@app.route("/logs")
def log_page(): return render_template("logs.html", items=logs.all())

@app.post("/logs/clear")
def logs_clear(): logs.clear(); return redirect(url_for("log_page"))

@app.errorhandler(413)
def too_large(e): flash("ファイルサイズは50MB以下にしてください。","error"); return redirect(url_for("audio"))

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000,debug=False)
