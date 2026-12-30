# Android Photo Backup：スマホの写真を USB で PC にコピー、全ファイルを照合、中断しても再開可能

![USB ケーブルをつないだスマートフォンと、その後ろの Phone Backup の文字](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **日本語** · [한국어](README.ko.md) · [Română](README.ro.md)

Android Photo Backup は、Android スマートフォンの写真、動画、書類を USB で Windows PC にコピーし、すべてのコピーを元のファイルと照合します。ケーブルが抜けても、つなぎ直すのを待って続きから再開します。スマートフォンのデータを削除することはありません。

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="Windows 版をダウンロード (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="チップを送る" height="46"></a>
</p>

**選ぶ理由**

- **新しいコピーをすべて確認**：1 ファイルずつ MD5 でスマートフォン側と照合します
- **バックアップから削除しない**：スマートフォンで消した写真も PC に残ります
- **切断されても続きから**：ケーブルが抜けたら待機し、つなぎ直すと再開します

> [!NOTE]
> **初期バージョン (0.1) です。** 実機でのテストは、まだ 1 台だけです。スマートフォンのデータを消す前に、コピーをいくつかご自身で開いて確認してください。

![デモ: Android Photo Backup](images/demo.gif)

## テスト状況

| 環境 | 結果 |
| --- | --- |
| 模擬スマートフォン：ケーブル抜け、コピーの破損、同名ファイル、特殊文字 | どの場合も、正しいファイルが残るか、明確なエラーが表示されました |
| OPPO Reno 13、Android 16 | 592 ファイル、4.75 GB を 3 分でコピー（31 MB/s）。別に行った MD5 の照合でも、すべて一致しました。接続が切れた後も、プログラムを閉じた後も、続きから再開できました。 |
| 同じスマートフォンの WhatsApp フォルダー | 約 20,000 個の小さなファイルを約 17 MB/s でコピーし、照合しました。フォルダー全体（73,614 ファイル）が終わる前にテストを止めました。 |
| Samsung Galaxy S22 Ultra | 以前のスクリプトでのみバックアップ。このバージョンでは未テストです |
| ほかの機種、iPhone | ほかの Android 機種は未テストです。iPhone では使えません。 |

## できること

- カメラの写真、画像、動画、ダウンロード、書類、録音、音楽、WhatsApp のメディアをコピーします。
- スマートフォンと PC の両方で MD5 を計算し、一致しなければコピーし直します。
- 後でもう一度実行すると、新しいファイルだけをコピーします。
- ファイルごとの結果を `_phone_backup.csv` に書き出します。
- Android が自動で作るサムネイルと、スマートフォンのごみ箱にある写真はコピーしません。
- `verify` はコピーを読み直します。壊れたり、なくなったりしたファイルは、次の `copy` でもう一度コピーします。

## 必要なもの

| 項目 | 必須 | 入手方法 |
| --- | --- | --- |
| Windows 10 / 11 | はい | Windows 11 でテスト済み |
| adb | はい | `winget install Google.PlatformTools` |
| USB デバッグ | はい | スマートフォンで、設定 → デバイス情報 → **ビルド番号** を 7 回タップし、開発者向けオプション → **USB デバッグ** をオン |
| データ転送用 USB ケーブル | はい | 充電専用のケーブルもあります |
| 空き容量 | はい | ファイルの容量に加えて 1 GB |
| Python 3.11+ | いいえ | コードを直接実行する場合のみ、Python 3.11 以降が必要です。ZIP 版では不要です。 |

## クイックスタート

![4 つの手順：接続、シミュレーション、コピー、緑の結果](images/steps.png)

1. 上のコマンドで adb をインストールし、USB デバッグをオンにします。
2. スマートフォンを接続してロックを解除し、画面の確認を許可します。
3. ZIP をダウンロードして展開し、**phone_backup.exe** を開きます。
4. バックアップ先のフォルダーをウィンドウにドラッグします。集計の後に `YES` と入力します。
5. **GREEN**（緑）が出るまで待ちます。**RED**（赤）の場合はもう一度実行し、スマートフォンからは何も削除しないでください。

## データを守る仕組み

- スマートフォンのファイルを削除、名前変更、変更することはありません。一時的なリストを書き込みますが、使用後に消去します。
- PC のファイルを上書きしません。同じ名前で内容が違う場合は、名前に文字を付け足します。
- スマートフォンで削除したファイルも、バックアップには残ります。
- データはすべて PC 内に残り、外部に送信されません。

## コマンドライン

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

共有ストレージ全体をコピーするには `--all`、複数台を接続しているときは `--serial` を使います。

## Claude Code、Codex などの AI ツールで使う

[`AGENTS.md`](AGENTS.md) に、AI が安全に作業するための手順があります。クローンしたフォルダーでツールを開き、次の文を貼り付けてください。

> AGENTS.md を読んで、まずシミュレーションを実行し、結果を説明してください。変更する前に必ず確認してください。

## ほかのツールとの比較

| ツール | すべてのコピーを MD5 で確認する？ |
|---|---|
| **Android Photo Backup** | **常に** |
| [adb-sync](https://github.com/arzkar/adb-sync) | いいえ。`--checksum` はコピー前にファイルを比較する |
| エクスプローラーでのコピー | その機能はない |

2026 年 12 月 30 日に確認。私のテストでは 592 ファイル（4.75 GB）を 31 MB/s でコピーし、すべて一致しました。adb-sync は PC からスマートフォンへのコピーもできます。

## よくある質問

**「No phone found」と表示されます。** 別のケーブルや USB ポートを試し、ロックを解除して、USB デバッグを確認してください。

**連絡先、メッセージ、アプリのデータもコピーしますか？** いいえ。共有ストレージのファイルだけです。

**エクスプローラーでドラッグするのと何が違いますか？** エクスプローラーはコピーを照合せず、ケーブルが抜けた後に再開もしません。

**終わったら USB デバッグをオフにしてもよいですか？** はい、オフにすることをおすすめします。

## その他の無料ツール

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ja.md): SD カードを 2 台のドライブにコピーし、全ファイルを検証
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ja.md): Lightroom Classic で露出とホワイトバランスを一括調整。自分の編集から学習
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ja.md): 書き出していない RAW 写真を見つけて別フォルダーへ移動
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ja.md): 納品済みの JPG 写真を約 3 分の 1 に縮小。元に戻せます
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ja.md): ADB で Android の不要アプリを無効化。root 不要、元に戻せます
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ja.md): root 化した LG webOS テレビのメモリを解放
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ja.md): 海外ラジオを PC で文字起こし。Claude 用 MCP サーバー付き
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ja.md): WordPress の固定ページと投稿の履歴を Git に保存

## 協力する

スマートフォンの機種、Android のバージョン、表示されたメッセージを [issue](../../issues) でお知らせください。`_phone_backup.csv` と `_phone_backup.tsv` にはファイルの一覧が含まれるため、投稿しないでください。

質問やアイデアは [Discussions](../../discussions) へどうぞ。

## ライセンス

[PolyForm Noncommercial 1.0.0](LICENSE)。 ご自身が有償で請け負う写真や動画の仕事も含め、無料で使えます。販売、サービスとしての提供、商用製品への組み込みを希望する場合は、事前に [issue](../../issues) でお問い合わせください。 Google, OPPO, Samsung, WhatsApp とは関係のない独立したプロジェクトです。自己責任でご使用ください。

バナーの写真 2 点（[メイン写真](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/)、[親指を立てた手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)）は Pixabay のもので、[Pixabay コンテンツライセンス](https://pixabay.com/service/license-summary/)が適用されます。
