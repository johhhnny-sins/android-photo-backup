# Android Photo Backup: फ़ोन की फ़ोटो USB से PC में कॉपी करें, हर फ़ाइल की जाँच के साथ

![Phone Backup शब्दों के सामने USB केबल से जुड़ा एक फ़ोन](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Android Photo Backup आपके Android फ़ोन की फ़ोटो, वीडियो और दस्तावेज़ USB से Windows PC में कॉपी करता है और हर कॉपी को फ़ोन की फ़ाइल से मिलाता है। केबल निकल जाए तो यह रुककर इंतज़ार करता है और फिर वहीं से आगे बढ़ता है। यह फ़ोन से कभी कुछ नहीं मिटाता।

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="Windows के लिए डाउनलोड करें (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="टिप देकर सहयोग करें" height="46"></a>
</p>

**यही क्यों**

- **हर नई कॉपी जाँचता है**: हर फ़ाइल MD5 से फ़ोन वाली फ़ाइल से मिलाई जाती है
- **बैकअप से कुछ नहीं मिटाता**: फ़ोन से मिटाई गई फ़ोटो PC पर बनी रहती हैं
- **कनेक्शन टूटने पर भी जारी**: केबल निकल जाए तो रुकता है और फिर आगे बढ़ता है

> [!NOTE]
> **शुरुआती संस्करण (0.1)।** अभी तक सिर्फ़ एक असली फ़ोन पर जाँचा गया है। फ़ोन खाली करने से पहले कुछ कॉपियाँ खुद खोलकर देख लें।

![डेमो: Android Photo Backup](images/demo.gif)

## क्या-क्या जाँचा गया

| सेटअप | नतीजा |
| --- | --- |
| नकली फ़ोन: केबल निकलना, खराब कॉपी, एक जैसे नाम, विशेष अक्षर | हर स्थिति में सही फ़ाइलें मिलीं या साफ़ त्रुटि दिखी |
| OPPO Reno 13, Android 16 | 592 फ़ाइलें, 4.75 GB, 3 मिनट में (31 MB/s)। अलग से की गई MD5 जाँच में सभी फ़ाइलें एक जैसी निकलीं। कनेक्शन टूटने और प्रोग्राम बंद होने के बाद भी काम आगे बढ़ा। |
| उसी फ़ोन का WhatsApp फ़ोल्डर | लगभग 20,000 छोटी फ़ाइलें करीब 17 MB/s से कॉपी हुईं और जाँची गईं। पूरा फ़ोल्डर (73,614 फ़ाइलें) खत्म होने से पहले मैंने टेस्ट रोक दिया। |
| Samsung Galaxy S22 Ultra | सिर्फ़ मेरी पुरानी स्क्रिप्ट से बैकअप लिया गया, इस संस्करण से नहीं |
| दूसरे फ़ोन, iPhone | दूसरे Android फ़ोन: जाँच नहीं हुई। iPhone पर नहीं चलता। |

## यह क्या करता है

- कैमरे की फ़ोटो, तस्वीरें, वीडियो, डाउनलोड, दस्तावेज़, रिकॉर्डिंग, संगीत और WhatsApp मीडिया कॉपी करता है।
- फ़ोन और PC दोनों पर MD5 निकालता है और अंतर होने पर फ़ाइल दोबारा कॉपी करता है।
- बाद में दोबारा चलाने पर सिर्फ़ नई फ़ाइलें कॉपी करता है।
- हर फ़ाइल का नतीजा `_phone_backup.csv` में लिखता है।
- Android के खुद बनाए थंबनेल और फ़ोन के ट्रैश में पड़ी फ़ोटो छोड़ देता है।
- `verify` कॉपियों को दोबारा पढ़ता है। कोई कॉपी खराब हो या गायब हो, तो अगला `copy` उसे फिर से ले आता है।

## ज़रूरी चीज़ें

| क्या | ज़रूरी? | कहाँ से मिलेगा |
| --- | --- | --- |
| Windows 10 / 11 | हाँ | Windows 11 पर जाँचा गया |
| adb | हाँ | `winget install Google.PlatformTools` |
| USB डीबगिंग | हाँ | फ़ोन पर: सेटिंग → फ़ोन के बारे में → **बिल्ड नंबर** पर 7 बार टैप करें, फिर डेवलपर विकल्प → **USB डीबगिंग** |
| USB डेटा केबल | हाँ | कुछ केबल सिर्फ़ चार्ज करती हैं |
| खाली जगह | हाँ | जितनी फ़ाइलें हैं उतनी, और 1 GB अलग से |
| Python 3.11+ | नहीं | सिर्फ़ कोड सीधे चलाने के लिए: Python 3.11 या नया। ZIP के लिए इसकी ज़रूरत नहीं। |

## जल्दी शुरू करें

![चार कदम: जोड़ें, सिमुलेशन, कॉपी, हरा नतीजा](images/steps.png)

1. ऊपर दिए कमांड से adb इंस्टॉल करें और USB डीबगिंग चालू करें।
2. फ़ोन जोड़ें, अनलॉक करें और स्क्रीन पर पूछे गए सवाल को स्वीकार करें।
3. ZIP डाउनलोड करके एक्सट्रैक्ट करें और **phone_backup.exe** खोलें।
4. बैकअप फ़ोल्डर को विंडो में खींचकर लाएँ। गिनती के बाद `YES` लिखें।
5. **GREEN** (हरा) आने तक रुकें। **RED** (लाल) आए तो दोबारा चलाएँ और फ़ोन से कुछ न मिटाएँ।

## आपका डेटा कैसे सुरक्षित रहता है

- यह फ़ोन की आपकी फ़ाइलें कभी नहीं मिटाता, न नाम बदलता है, न उनमें बदलाव करता है। सिर्फ़ एक अस्थायी सूची लिखता है और बाद में हटा देता है।
- PC की कोई फ़ाइल ओवरराइट नहीं करता। एक ही नाम की अलग फ़ाइल के नाम में कुछ अक्षर जोड़ देता है।
- फ़ोन से मिटाई गई फ़ाइलें बैकअप में बनी रहती हैं।
- सब कुछ आपके PC पर ही रहता है। कुछ भी अपलोड नहीं होता।

## कमांड लाइन

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

पूरे शेयर्ड स्टोरेज के लिए `--all` और एक से ज़्यादा फ़ोन जुड़े हों तो `--serial` इस्तेमाल करें।

## Claude Code, Codex या किसी और AI CLI के साथ इस्तेमाल

[`AGENTS.md`](AGENTS.md) AI एजेंट को बताता है कि सुरक्षित तरीके से काम कैसे करना है। क्लोन किए गए फ़ोल्डर में अपना टूल खोलें और यह पेस्ट करें:

> AGENTS.md पढ़ो। पहले सिमुलेशन चलाओ, नतीजा समझाओ और कुछ भी बदलने से पहले मुझसे पूछो।

## दूसरे टूल से तुलना

| टूल | हर कॉपी को MD5 से जाँचता है? |
|---|---|
| **Android Photo Backup** | **हमेशा** |
| [adb-sync](https://github.com/arzkar/adb-sync) | नहीं। `--checksum` कॉपी से पहले फ़ाइलें मिलाता है |
| Windows Explorer में कॉपी करना | ऐसा विकल्प नहीं है |

30 दिसंबर 2026 को जाँचा गया। मेरे टेस्ट में 592 फ़ाइलें (4.75 GB) 31 MB/s की रफ़्तार से कॉपी हुईं और सभी एक जैसी निकलीं। adb-sync PC से फ़ोन पर भी कॉपी कर सकता है।

## अक्सर पूछे जाने वाले सवाल

**“No phone found” लिखा आता है।** दूसरी केबल या USB पोर्ट आज़माएँ, फ़ोन अनलॉक करें और USB डीबगिंग जाँचें।

**क्या यह संपर्क, संदेश या ऐप का डेटा कॉपी करता है?** नहीं। सिर्फ़ शेयर्ड स्टोरेज की फ़ाइलें।

**Explorer में फ़ाइलें खींचने से यह बेहतर क्यों है?** Explorer कॉपियों को मिलाता नहीं और केबल निकलने के बाद काम आगे नहीं बढ़ाता।

**क्या बाद में USB डीबगिंग बंद कर सकते हैं?** हाँ, और बंद कर देना ही बेहतर है।

## और मुफ़्त टूल

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.hi.md): SD कार्ड को दो ड्राइव पर कॉपी करता है और हर फ़ाइल जाँचता है
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.hi.md): Lightroom Classic में एक साथ कई फ़ोटो का एक्सपोज़र और व्हाइट बैलेंस, आपकी अपनी एडिटिंग से सीखकर
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.hi.md): वे RAW फ़ोटो ढूँढता है जिन्हें आपने कभी एक्सपोर्ट नहीं किया और उन्हें अलग रखता है
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.hi.md): डिलीवर की गई JPG फ़ोटो को लगभग एक तिहाई आकार का बनाता है, वापस लाने की सुविधा के साथ
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.hi.md): ADB से Android के बेकार ऐप बंद करता है, बिना रूट, वापस चालू किए जा सकते हैं
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.hi.md): रूट किए हुए LG webOS टीवी की मेमोरी खाली करता है
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.hi.md): विदेशी रेडियो को आपके PC पर टेक्स्ट में बदलता है, Claude के लिए MCP सर्वर के साथ
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.hi.md): WordPress के पेज और पोस्ट का इतिहास Git में रखता है

## योगदान दें

[issue](../../issues) में फ़ोन का मॉडल, Android का संस्करण और दिखा हुआ संदेश लिखें। `_phone_backup.csv` या `_phone_backup.tsv` पोस्ट न करें, क्योंकि उनमें आपकी फ़ाइलों की सूची होती है।

कोई सवाल या सुझाव है? [Discussions](../../discussions) में लिखें।

## लाइसेंस

[PolyForm Noncommercial 1.0.0](LICENSE)। मुफ़्त, आपके अपने पैसे लेकर किए गए फ़ोटो और वीडियो काम के लिए भी। इसे बेचने, सेवा के रूप में देने या किसी व्यावसायिक उत्पाद में शामिल करने से पहले [issue](../../issues) में पूछें। यह स्वतंत्र प्रोजेक्ट है, Google, OPPO, Samsung, WhatsApp से इसका कोई संबंध नहीं। इस्तेमाल की ज़िम्मेदारी आपकी अपनी है।

बैनर की दोनों फ़ोटो ([मुख्य फ़ोटो](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/), [अंगूठा दिखाता हाथ](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) Pixabay से ली गई हैं और उन पर [Pixabay का कंटेंट लाइसेंस](https://pixabay.com/service/license-summary/) लागू रहता है।
