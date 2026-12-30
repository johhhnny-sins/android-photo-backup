# Android Photo Backup: copia las fotos del móvil al PC por USB, con verificación y reanudación

![Un móvil con cable USB delante de las palabras Phone Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Android Photo Backup copia por USB las fotos, los vídeos y los documentos de tu móvil Android a un PC con Windows. Compara cada copia con el archivo del móvil. Si se desconecta el cable, espera y continúa. Nunca borra nada del móvil.

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="Descargar para Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Deja una propina" height="46"></a>
</p>

**Por qué esta**

- **Comprueba cada copia nueva**: compara cada archivo con el del teléfono mediante MD5
- **Nunca borra de tu copia**: las fotos que borras del teléfono siguen en el PC
- **Sigue tras una desconexión**: si se suelta el cable, espera y continúa

> [!NOTE]
> **Versión inicial (0.1).** Probado hasta ahora en un solo móvil real. No vacíes el móvil sin abrir antes tú mismo algunas de las copias.

![Demostración: Android Photo Backup](images/demo.gif)

## Qué se ha probado

| Configuración | Resultado |
| --- | --- |
| Móvil simulado: cable desconectado, copias dañadas, nombres repetidos, letras especiales | En todos los casos, archivos correctos o un error claro |
| OPPO Reno 13, Android 16 | 592 archivos, 4,75 GB en 3 minutos (31 MB/s). Una comprobación MD5 aparte confirmó que todos eran idénticos. Continuó tras cortarse la conexión y tras cerrar el programa. |
| Carpeta de WhatsApp del mismo móvil | Unos 20.000 archivos pequeños copiados y verificados, a unos 17 MB/s. Detuve la prueba antes de terminar la carpeta (73.614 archivos). |
| Samsung Galaxy S22 Ultra | Copiado solo con mi script anterior, no con esta versión |
| Otros móviles, iPhone | Otros móviles Android: sin probar. En iPhone no funciona. |

## Qué hace

- Copia las fotos de la cámara, imágenes, vídeos, descargas, documentos, grabaciones, música y archivos multimedia de WhatsApp.
- Calcula la suma MD5 en el móvil y en el PC, y vuelve a copiar el archivo si no coinciden.
- Si la ejecutas más adelante, copia solo lo nuevo.
- Escribe una lista con el resultado de cada archivo: `_phone_backup.csv`.
- Omite las miniaturas que crea Android y las fotos de la papelera del móvil.
- `verify` vuelve a leer las copias. Si alguna está dañada o falta, el siguiente `copy` la trae de nuevo.

## Requisitos y dependencias

| Qué | ¿Obligatorio? | Cómo conseguirlo |
| --- | --- | --- |
| Windows 10 / 11 | Sí | Probado en Windows 11 |
| adb | Sí | `winget install Google.PlatformTools` |
| Depuración USB | Sí | En el móvil: Ajustes → Información del teléfono → toca 7 veces **Número de compilación**; después, Opciones de desarrollador → **Depuración USB** |
| Cable USB de datos | Sí | Algunos cables solo cargan |
| Espacio libre | Sí | Lo que ocupen los archivos, más 1 GB |
| Python 3.11+ | No | Solo para ejecutar el código: Python 3.11 o posterior. El ZIP no lo necesita. |

## Inicio rápido

![Cuatro pasos: conectar, simular, copiar y resultado verde](images/steps.png)

1. Instala adb con el comando de arriba y activa la depuración USB.
2. Conecta el móvil, desbloquéalo y acepta la pregunta en su pantalla.
3. Descarga el ZIP, extráelo y abre **phone_backup.exe**.
4. Arrastra la carpeta de la copia a la ventana. Tras el recuento, escribe `YES`.
5. Espera a ver **GREEN** (verde). Si aparece **RED** (rojo), ejecútala de nuevo y no borres nada del móvil.

## Qué protege tus datos

- Nunca borra, renombra ni cambia tus archivos del móvil. Solo escribe una lista temporal, que después elimina.
- Nunca sobrescribe un archivo del PC. Si hay otro distinto con el mismo nombre, añade un sufijo.
- Lo que borres del móvil sigue en la copia.
- Todo se queda en tu PC. No se sube nada a internet.

## Línea de comandos

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

Usa `--all` para todo el almacenamiento compartido y `--serial` si hay más de un móvil conectado.

## Úsalo con Claude Code, Codex u otra IA de terminal

[`AGENTS.md`](AGENTS.md) le indica al agente cómo trabajar de forma segura. Abre tu herramienta en la carpeta clonada y pega:

> Lee AGENTS.md. Ejecuta la simulación, explícame el resultado y pregúntame antes de cambiar nada.

## Comparación con otras herramientas

| Herramienta | ¿Comprueba cada copia con MD5? |
|---|---|
| **Android Photo Backup** | **Siempre** |
| [adb-sync](https://github.com/arzkar/adb-sync) | No. `--checksum` compara los archivos antes de copiar |
| Copiar en el Explorador de Windows | No tiene esa opción |

Comprobado el 30 de diciembre de 2026. En mi prueba se copiaron 592 archivos (4,75 GB) a 31 MB/s y todos eran idénticos. adb-sync también puede copiar del PC al teléfono.

## Preguntas frecuentes

**Dice «No phone found».** Prueba otro cable u otro puerto USB, desbloquea el móvil y comprueba la depuración USB.

**¿Copia contactos, mensajes o datos de aplicaciones?** No. Solo los archivos del almacenamiento compartido.

**¿Qué ventaja tiene frente a arrastrar los archivos en el Explorador?** El Explorador no compara las copias ni continúa cuando se desconecta el cable.

**¿Puedo desactivar después la depuración USB?** Sí, y es buena idea.

## Más herramientas gratuitas

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.es.md): Copia tarjetas SD a dos discos y verifica cada archivo
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.es.md): Exposición y balance de blancos por lotes en Lightroom Classic, aprendidos de tus propias ediciones
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.es.md): Encuentra las fotos RAW que nunca exportaste y las aparta
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.es.md): Reduce las fotos JPG entregadas a cerca de un tercio, con opción de deshacer
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.es.md): Desactiva el bloatware de Android por ADB, sin root y reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.es.md): Libera memoria en un televisor LG webOS con root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.es.md): Convierte la radio extranjera en texto en tu PC, con un servidor MCP para Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.es.md): Guarda en Git el historial de tus páginas y entradas de WordPress

## Contribuir

Abre un [issue](../../issues) con el modelo del móvil, la versión de Android y el mensaje que apareció. No publiques `_phone_backup.csv` ni `_phone_backup.tsv`: contienen la lista de tus archivos.

¿Tienes una pregunta o una idea? Escríbela en [Discussions](../../discussions).

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE). Gratis, también para tus propios trabajos de foto y vídeo pagados. Si quieres venderlo, ofrecerlo como servicio o incluirlo en un producto comercial, pregunta antes en un [issue](../../issues). Proyecto independiente, sin relación con Google, OPPO, Samsung, WhatsApp. Úsalo bajo tu propia responsabilidad.

El banner usa dos fotos de Pixabay ([foto principal](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/), [pulgar hacia arriba](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), que siguen sujetas a la [licencia de contenido de Pixabay](https://pixabay.com/service/license-summary/).
