# Android Photo Backup: 휴대전화 사진을 USB로 PC에 복사, 파일마다 검증하고 이어서 복사

![Phone Backup 글자 앞에 놓인 USB 케이블이 연결된 휴대전화](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · **한국어** · [Română](README.ro.md)

Android Photo Backup은 Android 휴대전화의 사진, 동영상, 문서를 USB로 Windows PC에 복사하고, 복사본을 하나하나 휴대전화의 파일과 비교합니다. 케이블이 빠지면 기다렸다가 이어서 진행합니다. 휴대전화에서는 아무것도 지우지 않습니다.

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="Windows용 다운로드 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="팁 보내기" height="46"></a>
</p>

**이 도구를 고르는 이유**

- **새 복사본을 모두 확인**: 파일마다 MD5로 휴대전화의 원본과 비교합니다
- **백업에서 아무것도 지우지 않음**: 휴대전화에서 지운 사진도 PC에 남습니다
- **연결이 끊겨도 이어서 진행**: 케이블이 빠지면 기다렸다가 계속합니다

> [!NOTE]
> **초기 버전(0.1)입니다.** 지금까지 실제 휴대전화 한 대에서만 테스트했습니다. 휴대전화를 비우기 전에 복사본 몇 개를 직접 열어 확인하세요.

![데모: Android Photo Backup](images/demo.gif)

## 테스트한 환경

| 환경 | 결과 |
| --- | --- |
| 모의 휴대전화: 케이블 분리, 손상된 복사본, 같은 이름, 특수 문자 | 모든 경우에 올바른 파일이 남거나 분명한 오류가 표시됨 |
| OPPO Reno 13, Android 16 | 파일 592개, 4.75GB를 3분에 복사(31MB/s). 따로 진행한 MD5 검사에서도 모두 일치했습니다. 연결이 끊긴 뒤에도, 프로그램을 닫은 뒤에도 이어서 복사했습니다. |
| 같은 휴대전화의 WhatsApp 폴더 | 작은 파일 약 20,000개를 약 17MB/s로 복사하고 검증했습니다. 폴더 전체(파일 73,614개)가 끝나기 전에 테스트를 멈췄습니다. |
| Samsung Galaxy S22 Ultra | 이전 스크립트로만 백업했으며 이 버전은 사용하지 않음 |
| 다른 휴대전화, iPhone | 다른 Android 휴대전화: 테스트하지 않음. iPhone에서는 작동하지 않습니다. |

## 하는 일

- 카메라 사진, 그림, 동영상, 다운로드, 문서, 녹음, 음악, WhatsApp 미디어를 복사합니다.
- 휴대전화와 PC에서 각각 MD5 값을 계산하고, 다르면 다시 복사합니다.
- 나중에 다시 실행하면 새 파일만 복사합니다.
- 파일별 결과를 `_phone_backup.csv`에 기록합니다.
- Android가 자동으로 만든 섬네일과 휴대전화 휴지통에 있는 사진은 건너뜁니다.
- `verify`는 복사본을 다시 읽습니다. 손상되거나 없어진 파일은 다음 `copy` 때 다시 가져옵니다.

## 필요한 것

| 항목 | 필수 여부 | 구하는 방법 |
| --- | --- | --- |
| Windows 10 / 11 | 필수 | Windows 11에서 테스트함 |
| adb | 필수 | `winget install Google.PlatformTools` |
| USB 디버깅 | 필수 | 휴대전화에서 설정 → 휴대전화 정보 → **빌드번호**를 7번 누른 뒤, 개발자 옵션 → **USB 디버깅** |
| 데이터용 USB 케이블 | 필수 | 충전만 되는 케이블도 있습니다 |
| 여유 공간 | 필수 | 파일 용량에 1GB를 더한 만큼 |
| Python 3.11+ | 아니요 | 코드를 직접 실행할 때만 Python 3.11 이상이 필요합니다. ZIP 버전에는 필요 없습니다. |

## 빠른 시작

![네 단계: 연결, 시뮬레이션, 복사, 초록색 결과](images/steps.png)

1. 위 명령으로 adb를 설치하고 USB 디버깅을 켭니다.
2. 휴대전화를 연결하고 잠금을 푼 뒤 화면의 질문을 허용합니다.
3. ZIP을 내려받아 압축을 풀고 **phone_backup.exe**를 엽니다.
4. 백업 폴더를 창으로 끌어다 놓습니다. 집계가 끝나면 `YES`를 입력합니다.
5. **GREEN**(초록)이 나올 때까지 기다립니다. **RED**(빨강)가 나오면 다시 실행하고, 휴대전화에서 아무것도 지우지 마세요.

## 데이터를 보호하는 방법

- 휴대전화의 파일을 지우거나, 이름을 바꾸거나, 수정하지 않습니다. 임시 목록만 쓰고 사용 후 지웁니다.
- PC의 파일을 덮어쓰지 않습니다. 이름이 같고 내용이 다르면 이름 뒤에 글자를 덧붙입니다.
- 휴대전화에서 지운 파일도 백업에는 남아 있습니다.
- 모든 파일은 PC에만 저장되며 업로드되지 않습니다.

## 명령줄

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

공유 저장공간 전체를 복사하려면 `--all`을, 휴대전화가 여러 대 연결되어 있으면 `--serial`을 사용하세요.

## Claude Code, Codex 등 AI 명령줄 도구와 함께 사용

[`AGENTS.md`](AGENTS.md)에 AI가 안전하게 작업하는 방법이 적혀 있습니다. 복제한 폴더에서 도구를 열고 다음을 붙여 넣으세요.

> AGENTS.md를 읽고 시뮬레이션을 실행한 뒤 결과를 설명해 줘. 무엇이든 바꾸기 전에 먼저 나에게 물어봐.

## 다른 도구와 비교

| 도구 | 모든 복사본을 MD5로 확인하나요? |
|---|---|
| **Android Photo Backup** | **항상** |
| [adb-sync](https://github.com/arzkar/adb-sync) | 아니요. `--checksum`은 복사 전에 파일을 비교합니다 |
| Windows 탐색기에서 복사 | 그런 옵션이 없음 |

2026년 12월 30일에 확인했습니다. 직접 테스트했을 때 파일 592개(4.75 GB)를 31 MB/s로 복사했고 모두 일치했습니다. adb-sync는 PC에서 휴대전화로도 복사할 수 있습니다.

## 자주 묻는 질문

**“No phone found”라고 나옵니다.** 다른 케이블이나 USB 포트를 써 보고, 잠금을 풀고, USB 디버깅을 확인하세요.

**연락처, 메시지, 앱 데이터도 복사하나요?** 아니요. 공유 저장공간의 파일만 복사합니다.

**탐색기에서 끌어다 놓는 것보다 무엇이 나은가요?** 탐색기는 복사본을 비교하지 않고, 케이블이 빠지면 이어서 복사하지도 않습니다.

**끝나고 USB 디버깅을 꺼도 되나요?** 네, 끄는 것이 좋습니다.

## 다른 무료 도구

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ko.md): SD 카드를 두 드라이브에 복사하고 모든 파일을 검증
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ko.md): Lightroom Classic에서 노출과 화이트 밸런스를 일괄 보정, 내 편집에서 학습
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ko.md): 내보내지 않은 RAW 사진을 찾아 따로 옮기기
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ko.md): 납품한 JPG 사진을 약 3분의 1 크기로 축소, 되돌리기 가능
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ko.md): ADB로 Android 불필요한 앱 비활성화, 루팅 불필요, 되돌리기 가능
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ko.md): 루팅된 LG webOS TV의 메모리 확보
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ko.md): 외국 라디오를 PC에서 텍스트로 변환, Claude용 MCP 서버 포함
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ko.md): WordPress 페이지와 글의 변경 기록을 Git에 저장

## 기여하기

휴대전화 모델, Android 버전, 표시된 메시지를 [issue](../../issues)로 알려 주세요. `_phone_backup.csv`와 `_phone_backup.tsv`에는 파일 목록이 들어 있으니 올리지 마세요.

질문이나 아이디어는 [Discussions](../../discussions)에 남겨 주세요.

## 라이선스

[PolyForm Noncommercial 1.0.0](LICENSE). 직접 맡은 유료 사진·영상 작업을 포함해 무료로 쓸 수 있습니다. 판매하거나 서비스로 제공하거나 상용 제품에 넣으려면 먼저 [issue](../../issues)로 문의하세요. Google, OPPO, Samsung, WhatsApp와(과) 관련 없는 독립 프로젝트입니다. 사용에 따른 책임은 사용자에게 있습니다.

배너에 쓰인 사진 두 장([메인 사진](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/), [엄지를 든 손](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/))은 Pixabay에서 가져왔으며 [Pixabay 콘텐츠 라이선스](https://pixabay.com/service/license-summary/)가 적용됩니다.
