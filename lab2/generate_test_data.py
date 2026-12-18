from pathlib import Path

from docx import Document
from msoffcrypto.format.ooxml import OOXMLFile
import msoffcrypto


DATA = Path(__file__).parent / "data"
DATA.mkdir(exist_ok=True)

plain_file = DATA / "lab_plain.docx"
encrypted_file = DATA / "lab_encrypted.docx"

test_password = "123"

document = Document()
document.add_heading("ААААААААААА", level=1)
document.add_paragraph("аааааааааааааааааааааааа")
document.save(plain_file)

with plain_file.open("rb") as source:
    with encrypted_file.open("wb") as target:
        OOXMLFile(source).encrypt(test_password, target)

candidates = [
    "password",
    "Office2013",
    test_password,
    "not-the-password",
    "qwerty123",
]

(DATA / "candidates.txt").write_text(
    "\n".join(candidates) + "\n",
    encoding="utf-8",
)

with encrypted_file.open("rb") as file:
    info = msoffcrypto.OfficeFile(file).info

salt = info["passwordSalt"]
verifier = info["encryptedVerifierHashInput"]
verifier_hash = info["encryptedVerifierHashValue"]

hashcat_line = (
    f"$office$*2013*{info['spinValue']}*"
    f"{info['passwordKeyBits']}*{len(salt)}*"
    f"{salt.hex()}*{verifier.hex()}*{verifier_hash[:32].hex()}"
)

(DATA / "hashcat_9600.txt").write_text(hashcat_line + "\n",encoding="ascii",)

print("Тестовые файлы созданы в:", DATA)
