# 各部署用チャイム＆案内出力装置（実装ベース）

## 内容
- `docs/基本設計書.md`：基本設計
- `docs/詳細設計書.md`：詳細設計
- `app.py` / `device/`：Python実装
- `templates/` / `static/`：日本語Web画面
- `requirements.txt`：Python依存パッケージ

## 起動（開発PC）
Python 3.13を用意し、仮想環境で実行します。

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Raspberry Pi OS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

ブラウザーで `http://127.0.0.1:5000` を開きます。
初期ログインは `admin` / `adminadmin` です。初回ログイン後はパスワード変更画面に誘導します。

## Raspberry Piでの注意
本実装は、Web画面・認証・予約管理・音声ファイル管理・予約判定・ログ管理を含む実装ベースです。
機器固有の動作（GPIO、OS時刻補正、NetworkManager設定反映、SNMPエージェント）は、実機の回路図・GPIO割当・OSサービス構成を確認してから有効化する必要があります。現段階では安全のためアダプター境界を設けています。これらを未確認のまま本番機で動かさないでください。

## 保存先
開発用データは `instance/` に作成します。本番では要件の `/boot/firmware/` にネットワーク設定・ログイン設定INIを配置するよう環境変数で指定してください。
- `CHIME_NETWORK_INI`
- `CHIME_LOGIN_INI`
- `CHIME_DATA_DIR`
- `CHIME_AUDIO_DIR`

## 重要な未確定・確認事項
1. 回路図に基づくGPIO番号とLED/初期化スイッチの極性。
2. NTP同期を担当するOSサービス（chrony / systemd-timesyncd等）と、Python側からの同期状態取得方法。
3. SNMP独自OIDの割当、型、値の表現。
4. MP3再生コマンド（例：`mpg123`）とI2S出力設定。
5. ネットワーク変更後の接続断に対する運用・復旧手順。
6. SDカード読み取り専用化時の書き込み可能領域・ログのメモリ保持方式。

## 安全上の注意
HTTP運用は要件に従い社内LAN限定です。HTTPでは通信内容が暗号化されません。信頼できる管理ネットワークに限定し、ルーター等で接続元を制限してください。
