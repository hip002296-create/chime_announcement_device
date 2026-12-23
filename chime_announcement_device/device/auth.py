import re
from werkzeug.security import generate_password_hash, check_password_hash
from device.config import read_ini, write_sections

USER_RE = re.compile(r"^[A-Za-z0-9_.-]{1,32}$")

class AuthManager:
    def __init__(self, path):
        self.path = path
        self.reload()

    def reload(self):
        d = read_ini(self.path, "Login", {"username":"admin", "password":"adminadmin"})
        self.username = d.get("username", "admin")
        hashed = d.get("password_hash", "")
        plain = d.get("password", "")
        if not hashed and plain:
            hashed = generate_password_hash(plain)
            write_sections(self.path, {"Login":{"username":self.username, "password_hash":hashed}})
        if not hashed:
            hashed = generate_password_hash("adminadmin")
        self.password_hash = hashed
        self.must_change = self.username == "admin" and check_password_hash(hashed, "adminadmin")

    def verify(self, username, password):
        return username == self.username and check_password_hash(self.password_hash, password)

    def change(self, current, username, password):
        if not self.verify(self.username, current):
            raise ValueError("現在のパスワードが正しくありません。")
        if not USER_RE.fullmatch(username):
            raise ValueError("ユーザー名は半角英数字、-、_、. の1〜32文字です。")
        if not 8 <= len(password) <= 64:
            raise ValueError("パスワードは8〜64文字で入力してください。")
        if password == current:
            raise ValueError("新しいパスワードは現在のパスワードと異なるものにしてください。")
        self.username = username
        self.password_hash = generate_password_hash(password)
        self.must_change = False
        write_sections(self.path, {"Login":{"username":username, "password_hash":self.password_hash}})
