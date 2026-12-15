import json
import os

from MODELS.admin import Admin


class Autentikasi:
    def __init__(self, nama_file="STORAGE/admin.json"):
        self.nama_file = nama_file

    def _muat_admin(self):
        if not os.path.exists(self.nama_file):
            raise FileNotFoundError(
                "File data admin tidak ditemukan."
            )
        try:
            with open(self.nama_file, "r", encoding="utf-8") as file:
                daftar_admin = json.load(file)
        except json.JSONDecodeError:
            raise ValueError(
                "File admin.json memiliki format JSON tidak valid."
            )
        return [Admin(data.get("username"), data.get("password"))
                for data in daftar_admin]

    def login(self, username, password):
        for admin in self._muat_admin():
            if admin.validasi_login(username, password):
                return True
        return False