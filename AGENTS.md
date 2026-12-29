# Instructions for AI coding agents

This repo copies files from an Android phone to a PC with adb and verifies them with MD5. The phone may hold the only copy of someone's photos.

## Requirements

- Windows 10 or 11, Python 3.11 or newer (`py phone_backup.py ...`, no packages), or `phone_backup.exe` from the release ZIP with the same commands
- adb: `winget install Google.PlatformTools`
- USB debugging turned on and accepted on the phone. Only the user can do that.

Do not run `phone_backup.py` without arguments: it asks questions in the window.

## Workflow

1. `py phone_backup.py list` shows the connected phones and folders.
2. Ask for the destination folder. Then `py phone_backup.py copy --to "E:\Phone" --dry-run`, and show the count, the size and the free space.
3. After the user confirms, run it without `--dry-run`. If the cable comes out, it waits.
4. Report the result: GREEN or RED, and every file that failed. RED: run the same command again.
5. Check again later: `py phone_backup.py verify --to "E:\Phone"`. RED: run `copy` again; it brings the damaged or missing files again.

## Rules

- Never delete, move or rename anything on the phone, with this tool or with adb.
- Do not say the phone is safe to wipe. Say what was verified, that only the chosen folders were copied, and that contacts, messages and app data are not included.
- This version was tested on one real phone (OPPO Reno 13). Ask the user to open some copies.
- Thumbnails made by Android and photos in the phone's trash are not copied. Say so.
- Do not post `_phone_backup.csv`, `_phone_backup.tsv` or phone serial numbers.

## Editing this repo

- `phone_backup.py` is the whole tool, standard library only. Tests: `py tests/test_phone_backup.py`, which uses `tests/fake_adb.py`.
- `images/demo.gif` is a 10 to 15 second recording of real output. Record it again when the output changes.
- “More free tools” lists the author’s other public tools. When a new one is published, add it here, in all 9 languages.
