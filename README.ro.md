# Android Photo Backup: copiază pozele de pe telefon pe PC prin USB, cu verificare și reluare

![Un telefon cu cablu USB, în fața cuvintelor Phone Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Română**

Android Photo Backup copiază prin USB pozele, filmele și documentele de pe telefonul Android pe un PC cu Windows. Compară fiecare copie cu fișierul de pe telefon. Dacă iese cablul, așteaptă și continuă. Nu șterge niciodată nimic de pe telefon.

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="Descarcă pentru Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Lasă un bacșiș" height="46"></a>
</p>

**De ce asta**

- **Verifică fiecare copie nouă**: compară fiecare fișier cu cel din telefon, prin MD5
- **Nu șterge nimic din backup**: pozele șterse din telefon rămân pe PC
- **Continuă după deconectare**: dacă iese cablul, așteaptă și merge mai departe

> [!NOTE]
> **Versiune timpurie (0.1).** Testată până acum pe un singur telefon real. Nu goli telefonul până nu deschizi chiar tu câteva dintre copii.

![Demo: Android Photo Backup](images/demo.gif)

## Ce s-a testat

| Configurație | Rezultat |
| --- | --- |
| Telefon simulat: cablu scos, copii stricate, nume identice, litere speciale | În toate cazurile, fișiere corecte sau o eroare clară |
| OPPO Reno 13, Android 16 | 592 de fișiere, 4,75 GB în 3 minute (31 MB/s). O verificare MD5 separată le-a găsit pe toate identice. A continuat după ce s-a întrerupt legătura și după ce programul a fost închis. |
| Folderul WhatsApp de pe același telefon | Aproximativ 20.000 de fișiere mici copiate și verificate, cu circa 17 MB/s. Am oprit testul înainte de finalul folderului (73.614 fișiere). |
| Samsung Galaxy S22 Ultra | Salvat doar cu scriptul meu mai vechi, nu cu versiunea asta |
| Alte telefoane, iPhone | Alte telefoane Android: netestate. Pe iPhone nu merge. |

## Ce face

- Copiază pozele din cameră, imaginile, filmele, descărcările, documentele, înregistrările, muzica și fișierele media din WhatsApp.
- Calculează suma MD5 pe telefon și pe PC și copiază din nou fișierul dacă diferă.
- Când o rulezi din nou, copiază doar ce e nou.
- Scrie o listă cu rezultatul fiecărui fișier: `_phone_backup.csv`.
- Sare peste miniaturile create de Android și peste pozele din coșul de gunoi al telefonului.
- `verify` recitește copiile. Dacă una e stricată sau lipsește, următorul `copy` o aduce din nou.

## Cerințe și dependențe

| Ce | Obligatoriu? | De unde îl iei |
| --- | --- | --- |
| Windows 10 / 11 | Da | Testat pe Windows 11 |
| adb | Da | `winget install Google.PlatformTools` |
| Depanare USB | Da | Pe telefon: Setări → Despre telefon → apeși de 7 ori pe **Numărul versiunii**, apoi Opțiuni pentru dezvoltatori → **Depanare USB** |
| Cablu USB de date | Da | Unele cabluri doar încarcă |
| Spațiu liber | Da | Cât ocupă fișierele, plus 1 GB |
| Python 3.11+ | Nu | Doar ca să rulezi codul: Python 3.11 sau mai nou. ZIP-ul nu are nevoie de el. |

## Pornire rapidă

![Patru pași: conectezi, simulezi, copiezi, rezultat verde](images/steps.png)

1. Instalează adb cu comanda de mai sus și pornește depanarea USB.
2. Conectează telefonul, deblochează-l și acceptă întrebarea de pe ecran.
3. Descarcă ZIP-ul, dezarhivează-l și deschide **phone_backup.exe**.
4. Trage folderul de backup în fereastră. După numărătoare, scrie `YES`.
5. Așteaptă **GREEN** (verde). Dacă apare **RED** (roșu), rulează din nou și nu șterge nimic de pe telefon.

## Ce îți protejează datele

- Nu șterge, nu redenumește și nu modifică fișierele tale de pe telefon. Scrie doar o listă temporară, pe care o șterge.
- Nu suprascrie niciodată un fișier de pe PC. Un fișier diferit cu același nume primește un sufix.
- Ce ștergi de pe telefon rămâne în backup.
- Totul rămâne pe PC-ul tău. Nimic nu se încarcă pe internet.

## Linia de comandă

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

Folosește `--all` pentru toată memoria partajată și `--serial` dacă ai mai multe telefoane conectate.

## Folosire cu Claude Code, Codex sau alt AI din terminal

[`AGENTS.md`](AGENTS.md) îi spune agentului cum să lucreze în siguranță. Deschide unealta în folderul clonat și lipește:

> Citește AGENTS.md. Rulează simularea, explică-mi rezultatul și întreabă-mă înainte să schimbi ceva.

## Față de alte programe

| Unealtă | Verifică fiecare copie cu MD5? |
|---|---|
| **Android Photo Backup** | **Mereu** |
| [adb-sync](https://github.com/arzkar/adb-sync) | Nu. `--checksum` compară fișierele înainte de copiere |
| Copiere în Windows Explorer | Nu are opțiunea asta |

Verificat pe 30 decembrie 2026. La testul meu, 592 de fișiere (4,75 GB) s-au copiat cu 31 MB/s și toate au fost identice. adb-sync poate copia și de pe PC pe telefon.

## Întrebări frecvente

**Scrie „No phone found”.** Încearcă alt cablu sau alt port USB, deblochează telefonul și verifică depanarea USB.

**Copiază contactele, mesajele sau datele aplicațiilor?** Nu. Doar fișierele din memoria partajată.

**De ce e mai bună decât copierea din Explorer?** Explorer nu compară copiile și nu continuă după ce iese cablul.

**Pot opri depanarea USB la final?** Da, și e bine să o faci.

## Alte unelte gratuite

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ro.md): Copiază cardurile SD pe două discuri și verifică fiecare fișier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ro.md): Expunere și temperatură de culoare în serie în Lightroom Classic, învățate din editările tale
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ro.md): Găsește pozele RAW pe care nu le-ai exportat și le mută separat
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ro.md): Face pozele JPG livrate de vreo trei ori mai mici, cu anulare
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ro.md): Oprește aplicațiile inutile de pe Android prin ADB, fără root, reversibil
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ro.md): Eliberează memorie pe un televizor LG webOS cu root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ro.md): Transformă radioul străin în text pe PC-ul tău, cu server MCP pentru Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ro.md): Păstrează în Git istoricul paginilor și articolelor WordPress

## Contribuie

Deschide un [issue](../../issues) cu modelul telefonului, versiunea de Android și mesajul primit. Nu publica `_phone_backup.csv` sau `_phone_backup.tsv`: conțin lista fișierelor tale.

Ai o întrebare sau o idee? Scrie în [Discussions](../../discussions).

## Licență

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, inclusiv pentru ședințele tale foto și video plătite. Dacă vrei să îl vinzi, să îl oferi ca serviciu sau să îl incluzi într-un produs comercial, anunță întâi printr-un [issue](../../issues). Proiect independent, fără legătură cu Google, OPPO, Samsung, WhatsApp. Îl folosești pe propria răspundere.

Bannerul folosește două poze de pe Pixabay ([poza principală](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/), [mâna cu degetul mare ridicat](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), care rămân sub [licența Pixabay](https://pixabay.com/service/license-summary/).
