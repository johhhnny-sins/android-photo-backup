# Android Photo Backup: Copy Photos From Phone to PC Over USB, Verified and Resumable

![A phone with a USB cable in front of the words Phone Backup](images/banner.png)

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Android Photo Backup copies the photos, videos and documents from your Android phone to a Windows PC over USB. It compares every copy with the file on the phone. If the cable comes out, it waits and continues. It never deletes anything from the phone.

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="Download for Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Leave a tip" height="46"></a>
</p>

**Why this one**

- **Checks every new copy**: each file is compared with the phone using MD5
- **Never deletes from your backup**: photos you delete from the phone stay on the PC
- **Continues after a disconnect**: if the cable comes out, it waits and goes on

> [!NOTE]
> **Early version (0.1).** Tested on one real phone so far. Do not empty your phone before you open some of the copies yourself.

![Demo: Android Photo Backup](images/demo.gif)

## What has been tested

| Setup | Status |
| --- | --- |
| Simulated phone: cable unplugged, damaged copies, equal names, special letters | Every case ended with correct files or a clear error |
| OPPO Reno 13, Android 16 | 592 files, 4.75 GB in 3 minutes (31 MB/s). A separate MD5 check found all of them identical. It continued after the connection was cut and after the program was closed. |
| WhatsApp folder on the same phone | About 20,000 small files copied and verified, at about 17 MB/s. I stopped the test before the end of the folder (73,614 files). |
| Samsung Galaxy S22 Ultra | Backed up with my earlier script only, not with this version |
| Other phones, iPhone | Other Android phones: not tested. iPhone: does not work. |

## What it does

- Copies camera photos, pictures, videos, downloads, documents, recordings, music and WhatsApp media.
- Calculates an MD5 checksum on the phone and on the PC, and copies the file again if they differ.
- Run it again later and it copies only what is new.
- Writes a list with the result for every file: `_phone_backup.csv`.
- Skips the thumbnails that Android makes by itself and the photos in the phone’s trash.
- `verify` reads the copies again. If one is damaged or missing, the next `copy` brings it again.

## Prerequisites and dependencies

| What | Needed? | How you get it |
| --- | --- | --- |
| Windows 10 / 11 | Yes | Tested on Windows 11 |
| adb | Yes | `winget install Google.PlatformTools` |
| USB debugging | Yes | On the phone: Settings → About phone → tap **Build number** 7 times, then Developer options → **USB debugging** |
| USB data cable | Yes | Some cables only charge |
| Free space | Yes | As much as the files take, plus 1 GB |
| Python 3.11+ | No | Only to run the code: Python 3.11 or newer. The ZIP does not need it. |

## Quick start

![Four steps: connect, dry run, copy, green result](images/steps.png)

1. Install adb with the command above and turn on USB debugging.
2. Connect the phone, unlock it and accept the question on its screen.
3. Download the ZIP, extract it and open **phone_backup.exe**.
4. Drag the backup folder into the window. After the count, type `YES`.
5. Wait for **GREEN**. If it says **RED**, run it again and do not delete anything from the phone.

## What keeps your data safe

- It never deletes, renames or changes your files on the phone. It only writes a temporary list, which it removes.
- It never overwrites a file on the PC. A different file with the same name gets a suffix.
- Files you delete on the phone stay in the backup.
- Everything stays on your PC. Nothing is uploaded.

## Command line

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

Use `--all` for the whole shared storage and `--serial` if more than one phone is connected.

## Use it with Claude Code, Codex or another AI CLI

[`AGENTS.md`](AGENTS.md) tells the agent how to run it safely. Open your tool in the cloned folder and paste:

> Read AGENTS.md. Run the simulation, explain the result, and ask me before you change anything.

## How it compares

| Tool | Checks every copy with MD5? |
|---|---|
| **Android Photo Backup** | **Always** |
| [adb-sync](https://github.com/arzkar/adb-sync) | No. `--checksum` compares files before copying |
| Copying in Windows Explorer | No such option |

Checked on 30 December 2026. In my test, 592 files (4.75 GB) were copied at 31 MB/s and all were identical. adb-sync can also copy from the PC to the phone.

## FAQ

**It says “No phone found”.** Try another cable or USB port, unlock the phone and check USB debugging.

**Does it copy contacts, messages or app data?** No. Only files in the shared storage.

**Why is it better than dragging files in Explorer?** Explorer does not compare the copies, and it does not continue after the cable comes out.

**Can I turn off USB debugging afterwards?** Yes, and it is a good idea.

## More free tools

- [SD Archive](https://github.com/johhhnny-sins/sd-archive): Copy SD cards to two drives and verify every file
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure): Batch exposure and white balance in Lightroom Classic, learned from your own edits
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup): Find the RAW photos you never exported and move them aside
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker): Make delivered JPG photos about three times smaller, with undo
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android): Turn off Android bloatware over ADB, no root, reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv): Free up memory on a rooted LG webOS TV
- [Remap LG Remote](https://github.com/johhhnny-sins/remap-lg-remote): Make any button of an LG Magic Remote work as another one, on a rooted webOS TV
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator): Turn foreign radio into text on your PC, with an MCP server for Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup): Keep the history of your WordPress pages and posts in Git

## Contributing

Open an [issue](../../issues) with your phone model, Android version and the message you got. Do not post `_phone_backup.csv` or `_phone_backup.tsv`, because they list your files.

Questions or ideas? Ask in [Discussions](../../discussions).

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free, including for your own paid photo and video work. To sell it, offer it as a service or build it into a commercial product, ask first in an [issue](../../issues). Independent project, not affiliated with Google, OPPO, Samsung, WhatsApp. Use at your own risk.

The banner uses two photos from Pixabay ([main photo](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/), [thumbs-up](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), which stay under the [Pixabay Content License](https://pixabay.com/service/license-summary/).
