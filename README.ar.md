<div dir="rtl">

# أداة Android Photo Backup: نسخ صور الهاتف إلى الحاسوب عبر USB مع التحقق من كل ملف

![هاتف موصول بكابل USB أمام عبارة Phone Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

تنسخ أداة Android Photo Backup الصور والفيديوهات والمستندات من هاتف Android إلى حاسوب بنظام Windows عبر USB، وتقارن كل نسخة بالملف الموجود على الهاتف. إذا انفصل الكابل تنتظر ثم تتابع من حيث توقفت. ولا تحذف أي شيء من الهاتف أبدًا.

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="تنزيل لنظام Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="اترك إكرامية" height="46"></a>
</p>

**لماذا هذه الأداة**

- **تتحقق من كل نسخة جديدة**: يُقارن كل ملف بنظيره في الهاتف عبر MD5
- **لا تحذف من نسختك الاحتياطية أبدًا**: الصور التي تحذفها من الهاتف تبقى على الحاسوب
- **تكمل بعد انقطاع الاتصال**: إذا انفصل الكابل تنتظر ثم تتابع

> **إصدار مبكر (0.1).** اختُبر حتى الآن على هاتف حقيقي واحد. لا تُفرغ هاتفك قبل أن تفتح بعض النسخ بنفسك.

![عرض توضيحي: Android Photo Backup](images/demo.gif)

## ما الذي جرى اختباره

| البيئة | النتيجة |
| --- | --- |
| هاتف محاكى: فصل الكابل، نسخ تالفة، أسماء متطابقة، أحرف خاصة | انتهت كل الحالات بملفات صحيحة أو برسالة خطأ واضحة |
| هاتف OPPO Reno 13 بنظام Android 16 | نُسخ 592 ملفًا بحجم 4.75 غيغابايت في 3 دقائق (31 ميغابايت/ث)، وأظهر فحص MD5 منفصل أنها كلها مطابقة. تابعت الأداة النسخ بعد انقطاع الاتصال وبعد إغلاق البرنامج. |
| مجلد WhatsApp على الهاتف نفسه | نُسخ نحو 20,000 ملف صغير وجرى التحقق منها بسرعة 17 ميغابايت/ث تقريبًا. أوقفتُ الاختبار قبل اكتمال المجلد (73,614 ملفًا). |
| هاتف Samsung Galaxy S22 Ultra | نُسخ احتياطيًا ببرنامجي النصي السابق فقط، لا بهذا الإصدار |
| هواتف أخرى وiPhone | هواتف Android الأخرى: لم تُختبر. لا تعمل الأداة مع iPhone. |

## ماذا تفعل الأداة

- تنسخ صور الكاميرا والصور الأخرى والفيديوهات والتنزيلات والمستندات والتسجيلات والموسيقى ووسائط WhatsApp.
- تحسب قيمة MD5 على الهاتف وعلى الحاسوب، وتعيد نسخ الملف إذا اختلفتا.
- عند تشغيلها لاحقًا تنسخ الملفات الجديدة فقط.
- تكتب نتيجة كل ملف في القائمة `_phone_backup.csv`.
- تتجاوز الصور المصغّرة التي ينشئها Android والصور الموجودة في سلة محذوفات الهاتف.
- يعيد `verify` قراءة النسخ. إذا كانت إحداها تالفة أو مفقودة فسيجلبها أمر `copy` التالي من جديد.

## المتطلبات والاعتماديات

| العنصر | ضروري؟ | كيف تحصل عليه |
| --- | --- | --- |
| Windows 10 / 11 | نعم | جرى الاختبار على Windows 11 |
| أداة adb | نعم | `winget install Google.PlatformTools` |
| تصحيح أخطاء USB | نعم | على الهاتف: الإعدادات ← حول الهاتف ← اضغط 7 مرات على **رقم الإصدار**، ثم خيارات المطوّر ← **تصحيح أخطاء USB** |
| كابل USB للبيانات | نعم | بعض الكابلات للشحن فقط |
| مساحة خالية | نعم | بقدر حجم الملفات، إضافةً إلى 1 غيغابايت |
| Python 3.11+ | لا | يلزم Python 3.11 أو أحدث لتشغيل الشيفرة مباشرةً فقط. نسخة ZIP لا تحتاج إليه. |

## البدء السريع

![أربع خطوات: التوصيل ثم المحاكاة ثم النسخ ثم النتيجة الخضراء](images/steps.png)

1. ثبّت adb بالأمر أعلاه وفعّل تصحيح أخطاء USB.
2. وصّل الهاتف وافتح قفله ووافق على السؤال الظاهر على شاشته.
3. نزّل ملف ZIP وفك ضغطه ثم افتح **phone_backup.exe**.
4. اسحب مجلد النسخ الاحتياطي إلى النافذة. بعد العدّ اكتب `YES`.
5. انتظر ظهور **GREEN** (أخضر). إذا ظهر **RED** (أحمر) فشغّلها مرة أخرى ولا تحذف شيئًا من الهاتف.

## كيف تُحمى بياناتك

- لا تحذف ملفاتك على الهاتف ولا تعيد تسميتها ولا تغيّرها. تكتب قائمة مؤقتة فقط ثم تزيلها.
- لا تستبدل أي ملف على الحاسوب. إذا وُجد ملف مختلف بالاسم نفسه تضيف لاحقة إلى الاسم.
- ما تحذفه من الهاتف يبقى في النسخة الاحتياطية.
- يبقى كل شيء على حاسوبك ولا يُرفع أي شيء إلى الإنترنت.

## سطر الأوامر

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

</div>

استخدم `--all` لنسخ كل مساحة التخزين المشتركة، و`--serial` إذا كان أكثر من هاتف موصولًا.

## الاستخدام مع Claude Code أو Codex أو أداة ذكاء اصطناعي أخرى

يشرح الملف [`AGENTS.md`](AGENTS.md) للوكيل كيف يعمل بأمان. افتح أداتك داخل المجلد المستنسخ والصق ما يلي:

> اقرأ الملف AGENTS.md. شغّل المحاكاة واشرح لي النتيجة، واسألني قبل أن تغيّر أي شيء.

## مقارنة بأدوات أخرى

| الأداة | هل تتحقق من كل نسخة عبر MD5؟ |
|---|---|
| **Android Photo Backup** | **دائمًا** |
| [adb-sync](https://github.com/arzkar/adb-sync) | لا. يقارن `--checksum` الملفات قبل النسخ |
| النسخ في مستكشف Windows | لا يوجد خيار كهذا |

جرى التحقق في 30 ديسمبر 2026. في اختباري نُسخ 592 ملفًا (4.75 GB) بسرعة 31 MB/s وكانت كلها مطابقة. يمكن لأداة adb-sync أيضًا النسخ من الحاسوب إلى الهاتف.

## الأسئلة الشائعة

**ماذا أفعل إذا ظهرت عبارة “No phone found”؟** جرّب كابلًا آخر أو منفذ USB آخر، وافتح قفل الهاتف، وتأكد من تصحيح أخطاء USB.

**هل تنسخ جهات الاتصال أو الرسائل أو بيانات التطبيقات؟** لا، تنسخ فقط الملفات الموجودة في مساحة التخزين المشتركة.

**ما ميزتها على سحب الملفات في مستكشف Windows؟** المستكشف لا يقارن النسخ ولا يتابع بعد انفصال الكابل.

**هل يمكنني إيقاف تصحيح أخطاء USB بعد الانتهاء؟** نعم، وهذا أفضل.

## المزيد من الأدوات المجانية

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ar.md): نسخ بطاقات SD إلى قرصين والتحقق من كل ملف
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ar.md): ضبط التعريض وتوازن اللون الأبيض دفعة واحدة في Lightroom Classic، بالتعلّم من تعديلاتك
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ar.md): العثور على صور RAW التي لم تصدّرها ونقلها إلى مجلد منفصل
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.ar.md): تصغير صور JPG المسلَّمة إلى نحو الثلث، مع إمكانية التراجع
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ar.md): تعطيل تطبيقات Android غير الضرورية عبر ADB، دون روت وقابل للتراجع
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ar.md): تحرير الذاكرة على تلفاز LG webOS يعمل بصلاحيات الروت
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ar.md): تحويل الإذاعات الأجنبية إلى نص على حاسوبك، مع خادم MCP لـ Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ar.md): حفظ سجل صفحات ومقالات WordPress في Git

## المساهمة

افتح [issue](../../issues) واذكر طراز الهاتف وإصدار Android والرسالة التي ظهرت. لا تنشر `_phone_backup.csv` ولا `_phone_backup.tsv` لأنهما يحتويان على قائمة ملفاتك.

لديك سؤال أو فكرة؟ اكتب في [Discussions](../../discussions).

## الترخيص

رخصة [PolyForm Noncommercial 1.0.0](LICENSE). مجاني، حتى في أعمال التصوير والفيديو المدفوعة التي تنفّذها بنفسك. إذا أردت بيعه أو تقديمه كخدمة أو دمجه في منتج تجاري، فاسأل أولًا عبر [issue](../../issues). مشروع مستقل لا علاقة له بـ Google, OPPO, Samsung, WhatsApp. الاستخدام على مسؤوليتك.

صورتا اللافتة ([الصورة الرئيسية](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/) و[يد بإبهام مرفوع](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) من Pixabay، وتبقيان خاضعتين لـ[رخصة محتوى Pixabay](https://pixabay.com/service/license-summary/).

</div>
