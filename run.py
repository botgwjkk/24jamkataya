#!/usr/bin/env python3
import os
import random
import string
import time

def generate_random_string(length=100):
    """Buat string acak"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def create_edit_delete_file():
    folder_name = "24"
    os.makedirs(folder_name, exist_ok=True)

    start_time = time.time()
    one_week_seconds = 7 * 24 * 60 * 60  # 7 hari dalam detik

    while (time.time() - start_time) < one_week_seconds:
        try:
            file_name = os.path.join(folder_name, f"{generate_random_string(8)}.txt")

            # Buat file baru
            with open(file_name, "w") as file:
                for _ in range(random.randint(10, 50)):
                    file.write(generate_random_string(100) + "\n")

            # Edit isi file langsung
            with open(file_name, "w") as file:
                for _ in range(random.randint(10, 50)):
                    file.write(generate_random_string(100) + "\n")

            # Hapus file
            os.remove(file_name)

        except Exception as e:
            print(f"Error: {e}")

    print("✅ Selesai: Script berjalan selama 1 minggu penuh.")

if __name__ == "__main__":
    print("🚀 Menjalankan aktivitas tanpa henti selama 1 minggu...")
    create_edit_delete_file()
