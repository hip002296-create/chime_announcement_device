
import re

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from device.config import read_ini, write_sections


USER_RE = re.compile(r"^[A-Za-z0-9_.-]{1,32}$")


class AuthManager:

    def __init__(self, path):
        self.path = path
        self.session_version = 0
        self.reload()

    def reload(self):
        data = read_ini(
            self.path,
            "Login",
            {
                "username": "admin",
                "password": "adminadmin"
            }
        )

        self.username = data.get("username", "admin")

        hashed = data.get("password_hash", "")
        plain = data.get("password", "")

        # ハッシュ値がない場合は平文から生成する
        if not hashed and plain:
            hashed = generate_password_hash(
                plain,
                method="scrypt"
            )

        # ハッシュ値が存在する場合も平文は削除する
        if hashed and plain:
            write_sections(
                self.path,
                {
                    "Login": {
                        "password": None
                    }
                }
            )

        # パスワード情報がない場合は初期パスワードを使用する
        if not hashed:
            hashed = generate_password_hash(
                "adminadmin",
                method="scrypt"
            )

        self.password_hash = hashed

        self.must_change = (
            self.username == "admin"
            and check_password_hash(
                self.password_hash,
                "adminadmin"
            )
        )

        # 初回の平文パスワードをハッシュ値として保存する
        if not data.get("password_hash") and plain:
            write_sections(
                self.path,
                {
                    "Login": {
                        "username": self.username,
                        "password_hash": self.password_hash,
                        "password": None
                    }
                }
            )

    def verify(self, username, password):
        if username != self.username:
            return False

        return check_password_hash(
            self.password_hash,
            password
        )

    def change(self, current, username, password):

        # 現在のパスワードを確認する
        if not self.verify(self.username, current):
            raise ValueError(
                "現在のパスワードが正しくありません。"
            )

        new_username = (username or "").strip()
        new_password = password or ""

        # 変更項目がない場合
        if not new_username and not new_password:
            raise ValueError(
                "新しいユーザー名またはパスワードを入力してください。"
            )

        # ユーザー名の変更
        if new_username:
            if not USER_RE.fullmatch(new_username):
                raise ValueError(
                    "ユーザー名は半角英数字、-、_、. の1〜32文字です。"
                )
        else:
            new_username = self.username

        # パスワードの変更
        new_password_hash = self.password_hash

        if new_password:

            if not 8 <= len(new_password) <= 64:
                raise ValueError(
                    "パスワードは8〜64文字で入力してください。"
                )

            if new_password == current:
                raise ValueError(
                    "新しいパスワードは現在のパスワードと異なるものにしてください。"
                )

            new_password_hash = generate_password_hash(
                new_password,
                method="scrypt"
            )

        # 実際に変更があるか確認する
        if (
            new_username == self.username
            and new_password_hash == self.password_hash
        ):
            raise ValueError(
                "変更する内容がありません。"
            )

        # 設定ファイルを更新する
        write_sections(
            self.path,
            {
                "Login": {
                    "username": new_username,
                    "password_hash": new_password_hash,
                    "password": None
                }
            }
        )

        self.username = new_username
        self.password_hash = new_password_hash

        self.must_change = (
            self.username == "admin"
            and check_password_hash(
                self.password_hash,
                "adminadmin"
            )
        )

        # 既存の全セッションを無効化する
        self.session_version += 1
