# Android Photo Backup : copier les photos du téléphone vers le PC en USB, avec vérification et reprise

![Un téléphone relié à un câble USB devant les mots Phone Backup](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Android Photo Backup copie en USB les photos, vidéos et documents de votre téléphone Android vers un PC Windows. Chaque copie est comparée au fichier du téléphone. Si le câble se débranche, l’outil attend puis continue. Il ne supprime jamais rien sur le téléphone.

<p align="center">
<a href="../../releases/latest/download/AndroidPhotoBackup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-1F6F96?style=for-the-badge&logoColor=white" alt="Télécharger pour Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Laisser un pourboire" height="46"></a>
</p>

**Pourquoi celui-ci**

- **Vérifie chaque nouvelle copie** : chaque fichier est comparé à celui du téléphone avec MD5
- **Ne supprime rien de votre sauvegarde** : les photos effacées du téléphone restent sur le PC
- **Reprend après une déconnexion** : si le câble se débranche, il attend puis continue

> [!NOTE]
> **Première version (0.1).** Testé pour l’instant sur un seul vrai téléphone. Ne videz pas votre téléphone avant d’avoir ouvert vous-même quelques copies.

![Démonstration: Android Photo Backup](images/demo.gif)

## Ce qui a été testé

| Configuration | Résultat |
| --- | --- |
| Téléphone simulé : câble débranché, copies endommagées, noms identiques, caractères spéciaux | Dans tous les cas, des fichiers corrects ou une erreur claire |
| OPPO Reno 13, Android 16 | 592 fichiers, 4,75 Go en 3 minutes (31 Mo/s). Une vérification MD5 séparée les a tous trouvés identiques. La copie a repris après une coupure de la connexion et après la fermeture du programme. |
| Dossier WhatsApp du même téléphone | Environ 20 000 petits fichiers copiés et vérifiés, à environ 17 Mo/s. J’ai arrêté le test avant la fin du dossier (73 614 fichiers). |
| Samsung Galaxy S22 Ultra | Sauvegardé uniquement avec mon ancien script, pas avec cette version |
| Autres téléphones, iPhone | Autres téléphones Android : non testés. Ne fonctionne pas avec un iPhone. |

## Ce que fait l’outil

- Copie les photos de l’appareil, images, vidéos, téléchargements, documents, enregistrements, musiques et médias WhatsApp.
- Calcule une somme MD5 sur le téléphone et sur le PC, et recopie le fichier si elles diffèrent.
- Relancé plus tard, il ne copie que les nouveautés.
- Écrit une liste avec le résultat de chaque fichier : `_phone_backup.csv`.
- Ignore les miniatures créées par Android et les photos de la corbeille du téléphone.
- `verify` relit les copies. Si l’une est endommagée ou manquante, le prochain `copy` la récupère.

## Prérequis et dépendances

| Élément | Obligatoire ? | Où le trouver |
| --- | --- | --- |
| Windows 10 / 11 | Oui | Testé sous Windows 11 |
| adb | Oui | `winget install Google.PlatformTools` |
| Débogage USB | Oui | Sur le téléphone : Paramètres → À propos du téléphone → appuyez 7 fois sur **Numéro de build**, puis Options pour les développeurs → **Débogage USB** |
| Câble USB de données | Oui | Certains câbles ne font que charger |
| Espace libre | Oui | Le poids des fichiers, plus 1 Go |
| Python 3.11+ | Non | Uniquement pour exécuter le code : Python 3.11 ou plus récent. Le ZIP n’en a pas besoin. |

## Démarrage rapide

![Quatre étapes : connecter, simuler, copier, résultat vert](images/steps.png)

1. Installez adb avec la commande ci-dessus et activez le débogage USB.
2. Branchez le téléphone, déverrouillez-le et acceptez la demande affichée à l’écran.
3. Téléchargez le ZIP, décompressez-le et ouvrez **phone_backup.exe**.
4. Faites glisser le dossier de sauvegarde dans la fenêtre. Après le comptage, tapez `YES`.
5. Attendez **GREEN** (vert). Si **RED** (rouge) s’affiche, relancez l’outil et ne supprimez rien sur le téléphone.

## Ce qui protège vos données

- Il ne supprime, ne renomme et ne modifie jamais vos fichiers sur le téléphone. Il y écrit seulement une liste temporaire, qu’il efface.
- Il n’écrase jamais un fichier du PC. Un fichier différent portant le même nom reçoit un suffixe.
- Ce que vous supprimez du téléphone reste dans la sauvegarde.
- Tout reste sur votre PC. Rien n’est envoyé sur Internet.

## Ligne de commande

```powershell
git clone https://github.com/johhhnny-sins/android-photo-backup
cd android-photo-backup
py phone_backup.py list
py phone_backup.py copy --to "E:\Phone" --dry-run
py phone_backup.py copy --to "E:\Phone"
py phone_backup.py copy --to "E:\Phone" --folders DCIM,Pictures
py phone_backup.py verify --to "E:\Phone"
```

Utilisez `--all` pour tout le stockage partagé et `--serial` si plusieurs téléphones sont branchés.

## Utilisation avec Claude Code, Codex ou une autre IA en terminal

[`AGENTS.md`](AGENTS.md) explique à l’agent comment travailler sans risque. Ouvrez votre outil dans le dossier cloné et collez :

> Lis AGENTS.md. Lance la simulation, explique-moi le résultat et demande-moi avant toute modification.

## Comparaison avec d’autres outils

| Outil | Vérifie chaque copie avec MD5 ? |
|---|---|
| **Android Photo Backup** | **Toujours** |
| [adb-sync](https://github.com/arzkar/adb-sync) | Non. `--checksum` compare les fichiers avant la copie |
| Copie dans l’Explorateur Windows | Pas d’option pour cela |

Vérifié le 30 décembre 2026. Lors de mon test, 592 fichiers (4,75 GB) ont été copiés à 31 MB/s et tous étaient identiques. adb-sync peut aussi copier du PC vers le téléphone.

## Questions fréquentes

**Le message « No phone found » s’affiche.** Essayez un autre câble ou un autre port USB, déverrouillez le téléphone et vérifiez le débogage USB.

**Copie-t-il les contacts, les messages ou les données des applications ?** Non. Uniquement les fichiers du stockage partagé.

**Quel avantage par rapport à un glisser-déposer dans l’Explorateur ?** L’Explorateur ne compare pas les copies et ne reprend pas après une déconnexion du câble.

**Puis-je désactiver ensuite le débogage USB ?** Oui, et c’est conseillé.

## D’autres outils gratuits

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.fr.md): Copie les cartes SD sur deux disques et vérifie chaque fichier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.fr.md): Exposition et balance des blancs par lot dans Lightroom Classic, apprises de vos propres retouches
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.fr.md): Trouve les photos RAW jamais exportées et les met de côté
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.fr.md): Réduit les photos JPG livrées à environ un tiers, avec annulation
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.fr.md): Désactive les applications inutiles d’Android via ADB, sans root, réversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.fr.md): Libère de la mémoire sur un téléviseur LG webOS rooté
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.fr.md): Transforme la radio étrangère en texte sur votre PC, avec un serveur MCP pour Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.fr.md): Garde dans Git l’historique de vos pages et articles WordPress

## Contribuer

Ouvrez une [issue](../../issues) avec le modèle du téléphone, la version d’Android et le message obtenu. Ne publiez ni `_phone_backup.csv` ni `_phone_backup.tsv` : ils contiennent la liste de vos fichiers.

Une question ou une idée ? Écrivez dans [Discussions](../../discussions).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, y compris pour vos propres prestations photo et vidéo rémunérées. Pour le vendre, le proposer comme service ou l’intégrer à un produit commercial, demandez d’abord dans une [issue](../../issues). Projet indépendant, sans lien avec Google, OPPO, Samsung, WhatsApp. À utiliser à vos risques.

La bannière utilise deux photos de Pixabay ([photo principale](https://pixabay.com/photos/smartphone-phone-charger-loading-1641906/), [pouce levé](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), qui restent soumises à la [licence de contenu Pixabay](https://pixabay.com/service/license-summary/).
