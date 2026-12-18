## Что входит в проект

- `generate_test_data.py` — создаёт простой DOCX, шифрует его,
  записывает небольшой фиксированный набор тестовых паролей и вход Hashcat.
- `check_candidates.py` — проверяет этот фиксированный набор против
  созданного генератором файла.
- `data/lab_plain.docx` — открытый документ.
- `data/lab_encrypted.docx` — тот же документ, защищённый тестовым паролем.
- `data/candidates.txt` — проверочные варианты паролей.
- `data/hashcat_9600.txt` — запись для режима Hashcat 9600.

Генератор использует `msoffcrypto-tool`.

## Требования

- Python 3.10+
- `python-docx`
- `msoffcrypto-tool`
- `pycryptodome`
- Hashcat для второго измерения

## Последовательность действий

1. Установить зависимости: `python -m pip install python-docx msoffcrypto-tool pycryptodome`.
2. Создать тестовый файл и Hashcat-вход, пароль записать как значение переменной test_password:
   `python generate_test_data.py`.
3. Измерить Python-проверку: `python check_candidates.py`.
4. Установить Hashcat.
5. Проверить тот же файл-кандидатами из `data/candidates.txt` в режиме `9600`, используя файл `data/hashcat_9600.txt`:
 .\hashcat.exe -D 1 -m 9600 -a 0 -w 1 "$env:USERPROFILE\Desktop\мифи\спша\lab2\data\hashcat_9600.txt" "$env:USERPROFILE\Desktop\мифи\спша\lab2\data\candidates.txt" --potfile-disable

      - .\hashcat.exe — запустить hashcat.exe из текущей папки.
      - -D 1 — использовать устройства типа CPU. Iris Xe в этой проверке пропускается.
      - -m 9600 — режим Hashcat для MS Office 2013.
      - -a 0 — проверять кандидатов из словаря.
      - -w 1 — низкий профиль нагрузки.
      - Первый путь — файл хеша hashcat_9600.txt; второй — список кандидатов candidates.txt.
      - --potfile-disable — не сохранять найденный пароль в постоянный potfile; результат отображается в консоли.

6. Записать версию Hashcat, ОС, CPU/GPU, число проверенных кандидатов, время и найденный результат.


## Аппаратная конфигурация среды

- Windows 11 x64, сборка 26300
- Intel Core i5-1335U, 10 ядер / 12 логических процессоров
- ОЗУ: около 7,7 ГБ
- Intel Iris Xe Graphics — обнаружена, но командой выбрана только CPU
- Hashcat 8.1.0, Intel CPU OpenCL Runtime 26.0.0
