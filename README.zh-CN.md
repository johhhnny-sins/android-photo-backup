# Android Photo Backup：用 USB 把手机照片复制到电脑，逐个校验，可断点续传

![一部连着 USB 数据线的手机，背后是 Phone Backup 字样](images/banner.png)

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Android Photo Backup 通过 USB 把安卓手机里的照片、视频和文档复制到 Windows 电脑，并把每份副本与手机上的文件进行比对。数据线脱落时，它会等待，重新接好后继续。它绝不会删除手机上的任何内容。

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="下载 Windows 版 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="打赏支持" height="46"></a>
</p>

**为什么选它**

- **检查每个新副本**：每个文件都用 MD5 与手机上的原文件比对
- **绝不删除备份**：手机上删掉的照片仍保留在电脑上
- **断开后可继续**：数据线脱落时会等待，然后接着复制

> [!NOTE]
> **早期版本 (0.1)。** 目前只在一部真实手机上测试过。清空手机之前，请亲自打开一些副本确认。

![演示: Android Photo Backup](images/demo.gif)

## 测试情况

| 环境 | 结果 |
| --- | --- |
| 模拟手机：拔掉数据线、副本损坏、文件重名、特殊字符 | 每种情况最终都得到正确的文件或明确的错误提示 |
| OPPO Reno 13，Android 16 | 592 个文件，4.75 GB，用时 3 分钟（31 MB/s）。另外单独进行的 MD5 校验显示全部一致。连接中断和程序被关闭后都能继续。 |
| 同一部手机的 WhatsApp 文件夹 | 约 20,000 个小文件已复制并校验，速度约 17 MB/s。整个文件夹（73,614 个文件）复制完之前，我停止了测试。 |
| 三星 Galaxy S22 Ultra | 只用我之前的脚本备份过，未用此版本 |
| 其他手机、iPhone | 其他安卓手机：未测试。不支持 iPhone。 |

## 功能

- 复制相机照片、图片、视频、下载内容、文档、录音、音乐和 WhatsApp 媒体文件。
- 在手机和电脑上分别计算 MD5 校验值，不一致就重新复制。
- 以后再次运行时，只复制新增的内容。
- 把每个文件的结果写入列表：`_phone_backup.csv`。
- 跳过 Android 自动生成的缩略图和手机回收站中的照片。
- `verify` 会重新读取副本。如果有副本损坏或丢失，下次运行 `copy` 时会重新复制。

## 系统要求和依赖

| 项目 | 是否必需 | 获取方式 |
| --- | --- | --- |
| Windows 10 / 11 | 是 | 已在 Windows 11 上测试 |
| adb | 是 | `winget install Google.PlatformTools` |
| USB 调试 | 是 | 在手机上：设置 → 关于手机 → 连续点击 **版本号** 7 次，然后进入开发者选项 → **USB 调试** |
| USB 数据线 | 是 | 有些线只能充电 |
| 可用空间 | 是 | 文件所占的大小，再加 1 GB |
| Python 3.11+ | 否 | 仅在直接运行源代码时需要：Python 3.11 或更高版本。ZIP 版不需要。 |

## 快速开始

![四个步骤：连接、模拟、复制、显示绿色结果](images/steps.png)

1. 用上面的命令安装 adb，并打开 USB 调试。
2. 连接手机，解锁，并在屏幕上允许调试。
3. 下载并解压 ZIP，打开 **phone_backup.exe**。
4. 把备份文件夹拖到窗口中。统计完成后，输入 `YES`。
5. 等待显示 **GREEN**（绿色）。如果显示 **RED**（红色），请再运行一次，不要删除手机上的任何内容。

## 如何保护你的数据

- 绝不会删除、重命名或更改你手机上的文件，只写入一个临时列表，用完即删。
- 绝不会覆盖电脑上的文件。同名但内容不同的文件会加上后缀。
- 你从手机上删除的文件仍保留在备份中。
- 所有内容都留在你的电脑上，不会上传。

## 命令行

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

使用 `--all` 复制整个共享存储空间；连接了多部手机时，用 `--serial` 指定其中一部。

## 配合 Claude Code、Codex 或其他 AI 命令行工具使用

[`AGENTS.md`](AGENTS.md) 会告诉 AI 如何安全操作。在克隆的文件夹中打开你的工具，然后粘贴：

> 阅读 AGENTS.md。先运行模拟，向我解释结果，在做任何更改之前先问我。

## 与其他工具对比

| 工具 | 用 MD5 校验每个副本？ |
|---|---|
| **Android Photo Backup** | **始终** |
| [adb-sync](https://github.com/arzkar/adb-sync) | 否。`--checksum` 在复制前比较文件 |
| 在 Windows 资源管理器中复制 | 没有此选项 |

核对日期：2026 年 12 月 30 日。在我的测试中，592 个文件（4.75 GB）以 31 MB/s 的速度复制，全部一致。adb-sync 还可以从电脑复制到手机。

## 常见问题

**显示“No phone found”怎么办？** 换一根数据线或换一个 USB 接口，解锁手机，并检查 USB 调试是否打开。

**会复制联系人、短信或应用数据吗？** 不会，只复制共享存储空间中的文件。

**与在资源管理器中拖动文件相比有什么好处？** 资源管理器不会比对副本，数据线脱落后也不会继续。

**之后可以关闭 USB 调试吗？** 可以，也建议这样做。

## 更多免费工具

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.zh-CN.md): 将 SD 卡复制到两个硬盘并校验每个文件
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.zh-CN.md): 在 Lightroom Classic 中批量调整曝光和白平衡，从你自己的修图中学习
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.zh-CN.md): 找出从未导出的 RAW 照片并移到单独的文件夹
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.zh-CN.md): 将已交付的 JPG 照片缩小到约三分之一，可撤销
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.zh-CN.md): 通过 ADB 停用安卓预装软件，无需 root，可恢复
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.zh-CN.md): 为已 root 的 LG webOS 电视释放内存
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.zh-CN.md): 在电脑上把外语广播转成文字，并为 Claude 提供 MCP 服务器
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.zh-CN.md): 用 Git 保存 WordPress 页面和文章的历史记录

## 参与贡献

请提交 [issue](../../issues)，写明手机型号、Android 版本和看到的提示。请不要发布 `_phone_backup.csv` 或 `_phone_backup.tsv`，其中包含你的文件列表。

有问题或想法？欢迎到 [Discussions](../../discussions) 交流。

## 许可证

[PolyForm Noncommercial 1.0.0](LICENSE)。 可免费使用，包括用于你自己的收费摄影和视频工作。如果要出售、作为服务提供或集成到商业产品中，请先通过 [issue](../../issues) 联系。 本项目为独立项目，与 Google, OPPO, Samsung, WhatsApp 无关。使用风险由你自行承担。

横幅中的两张照片来自 Pixabay（[主图](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/)、[竖起大拇指的手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)），仍适用 [Pixabay 内容许可](https://pixabay.com/service/license-summary/)。
