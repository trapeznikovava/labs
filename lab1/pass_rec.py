import argparse
import hashlib
import hmac
import itertools
import sys

CHARS = {
    'a': 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
    'd': '0123456789',
    'l': 'abcdefghijklmnopqrstuvwxyz',
    'u': 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
}

def prf(key, msg, hash_func):
    return hmac.new(key, msg, hash_func).digest()

def get_data_from_file(filename):
    with open(filename, 'r') as f:
        content = f.read().strip()
    parts = content.split('*')
    Ni, Nr, g_x, g_y, Ci, Cr, SAi, IDr, HASH = [bytes.fromhex(p) for p in parts]
    return Ni, Nr, g_x, g_y, Ci, Cr, SAi, IDr, HASH


parser = argparse.ArgumentParser()
parser.add_argument('-m', '--mask', required=True, help='Маска (a, d, 1, u)')
parser.add_argument('file')
args = parser.parse_args()

Ni, Nr, g_x, g_y, Ci, Cr, SAi, IDr, HASH = get_data_from_file(args.file)

if len(HASH) == 16:
    hash_func = hashlib.md5
elif len(HASH) == 20:
    hash_func = hashlib.sha1

alp = []
for ch in args.mask:
    if ch not in CHARS:
        print(f"Неизвестный символ маски: {ch}")
        sys.exit(1)
    alp.append(CHARS[ch])

total = 1
for a in alp:
    total *= len(a)
print(f"Всего комбинаций: {total}")

count = 0
for combo in itertools.product(*alp):
    password = ''.join(combo)
    psk = password.encode()
    skeyid = prf(psk, Ni + Nr, hash_func)
    hash_calc = prf(skeyid, g_y + g_x + Cr + Ci + SAi + IDr, hash_func)
    if hash_calc == HASH:
        print(f"\nПароль найден: {password}")
        break
    count += 1

if(count == total):
    print("\nПароль не найден")
