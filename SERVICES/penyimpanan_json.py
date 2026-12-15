import json
import os

class PenyimpananJSON:

    def __init__(self, nama_file):
        self.nama_file = nama_file

    def baca(self):
        try:
            with open(self.nama_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            raise ValueError(
                f"Isi file {self.nama_file} tidak memiliki format JSON yang valid."
            )

    def simpan(self, data):
        folder = os.path.dirname(self.nama_file)

        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(self.nama_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)