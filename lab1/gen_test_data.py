import argparse
import hashlib
import hmac
import os
import sys


def load_fixed(path="Контрольные данные.txt"):
    if not os.path.exists(path):
        print(f"Файл не найден")
        sys.exit(1)
    fields = {}
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or ":" not in line:
                continue
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            fields[key] = bytes.fromhex(value)
    return fields

def prf(key, msg, hash_func):
    return hmac.new(key, msg, hash_func).digest()

parser = argparse.ArgumentParser()
parser.add_argument('-m', '--mode', choices=['md5', 'sha1'], required=True)
parser.add_argument('-p', '--password', required=True)
args = parser.parse_args()

D = load_fixed()
Ni, Nr, g_x, g_y, Ci, Cr, SAi, IDr = D["Ni"], D["Nr"], D["g_x"], D["g_y"], D["Ci"], D["Cr"], D["SAi"], D["IDr"]

if args.mode == 'md5':
    hash_func = hashlib.md5 
else:
    hash_func = hashlib.sha1

psk = args.password.encode()

skeyid = prf(psk, Ni + Nr, hash_func)
hash_r = prf(skeyid, g_y + g_x + Cr + Ci + SAi + IDr, hash_func)

out = f"{Ni.hex()}*{Nr.hex()}*{g_x.hex()}*{g_y.hex()}*{Ci.hex()}*{Cr.hex()}*{SAi.hex()}*{IDr.hex()}*{hash_r.hex()}"
print(out)
