"""Самостоятельная проверка только созданного учебного DOCX."""

from pathlib import Path
import hashlib
import hmac
import struct
import time

import msoffcrypto
from Crypto.Cipher import AES


DATA = Path(__file__).parent / "data"


def password_hash(password, salt, algorithm, spin_count):
    h = hashlib.new(algorithm, salt + password.encode("utf-16le"))
    for i in range(spin_count):
        h = hashlib.new(algorithm, struct.pack("<I", i) + h.digest())
    return h.digest()


def derive_key(last_hash, block_key, algorithm, key_bits):
    digest = hashlib.new(algorithm, last_hash + block_key).digest()
    return digest[: key_bits // 8]


def check_password(password, info):
    salt = info["passwordSalt"]
    algorithm = info["passwordHashAlgorithm"]
    last_hash = password_hash(password, salt, algorithm, info["spinValue"])
    bits = info["passwordKeyBits"]

    key1 = derive_key(last_hash, bytes.fromhex("fea7d2763b4b9e79"), algorithm, bits)
    key2 = derive_key(last_hash, bytes.fromhex("d7aa0f6d3061344e"), algorithm, bits)

    verifier = AES.new(key1, AES.MODE_CBC, salt).decrypt(info["encryptedVerifierHashInput"])
    saved_hash = AES.new(key2, AES.MODE_CBC, salt).decrypt(info["encryptedVerifierHashValue"])
    actual_hash = hashlib.new(algorithm, verifier).digest()

    return actual_hash == saved_hash[: len(actual_hash)]


with (DATA / "lab_encrypted.docx").open("rb") as file:
    info = msoffcrypto.OfficeFile(file).info

with (DATA / "candidates.txt").open(encoding="utf-8") as file:
    candidates = [line.strip() for line in file if line.strip()]

start = time.perf_counter()
attempts = 0
found = False

for password in candidates:
    attempts += 1
    if check_password(password, info):
        print("Подошёл тестовый пароль:", password)
        found = True
        break
    print("Не подошёл:", password)

print("Проверено вариантов:", attempts)
print(f"Время проверки: {time.perf_counter() - start:.3f} секунд")
if not found:
    print("Подходящего пароля в учебном списке нет.")
