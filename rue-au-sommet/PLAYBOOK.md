# « De la rue au sommet » — run quotidien automatique (chaîne 1 Jour 1 Choix)

> **ÉTAT AU 6 DÉC. 2026 — LIRE D'ABORD.** Le dossier de travail de la session (scratchpad) a été effacé
> le 6 déc. : moteur d'animation (ep/ep.py, ep3, ep4, ep5, audio.py), script de voix auto/tts.py et
> polices sont PERDUS. Ce qui a pu être récupéré est dans `recovered/` (ep7.py complet, scènes des
> ép. 8 à 11, signatures des helpers). Tant que Noé n'a pas dit s'il veut qu'on reconstruise le moteur
> ou qu'on mette la série en pause : NE PAS essayer de produire un épisode. Au run quotidien, seulement
> reprogrammer le run du lendemain et, si Edge est connecté, compter les votes OUVRIR / FERMÉE de l'ép. 11
> et les noter dans STORY.md. Edge n'est plus connecté depuis le 27 nov.

## Règles de Noé (toujours valables)
- Épisode quotidien automatique, voix neurale (fr-FR-HenriNeural via edge-tts ; jamais Rémy).
- Publication directe, plus de Metricool ; copie de la vidéo dans ce dépôt (videos/DeLaRueAuSommet_EpNN.mp4).
- Uniquement sur les comptes de la chaîne : YouTube « 1jour1histoire » (UCH1FzaGfLC2x_jAUzU9i5NQ),
  TikTok @1jour1histoire676, Instagram @1jour1histoire67. Jamais les comptes perso.
- Navigateur : Edge (extension Claude in Chrome, deviceId 1f793a53-2c61-41ee-bd69-3d158ec821c5).
  JAMAIS le Chrome perso (88efa203-…). Si Edge n'est pas connecté : ne rien publier, prévenir Noé une fois.
- Ne pas faire un choix de consentement Meta (pub/abonnement) à la place de Noé.
- Si les votes ne peuvent pas être comptés, ne pas produire l'épisode au hasard (les votes décident).

## Écriture (règles de croissance, doc projet claude/strategie-croissance.md)
- l1 accroche choc = image la plus forte, qui est aussi la dernière image (boucle).
- l2 « Mais d'abord : vous avez voté… » (+ % si ≥ 5 votes). Rebondissement toutes les 8–10 s.
- Fin : dilemme, « Écris A ou B en commentaire. » / « La majorité décide de l'épisode N+1. »
- 20–25 lignes, 61–70 s. Personnages inventés, clubs réels, pas de logos. Sous-titres mot à mot (y≈356/480).

## Recettes de publication (testées)
- YouTube : studio.youtube.com/channel/UCH1FzaGfLC2x_jAUzU9i5NQ/videos/upload?d=ud > file_upload > titre
  (#title-textarea #textbox : focus + selectAll + taper) > description > « Non, elle n'est pas conçue pour les
  enfants » > #next-button ×3 > « Programmer » > date (triple-clic + « 26 nov. 2026 » + Entrée) > heure
  (input hh:mm : focus/select + « 18:00 » + Entrée) > #done-button.
- TikTok : tiktokstudio/upload ; vérifier `fetch('/passport/web/account/info/?aid=1988')` → 1jour1histoire676 ;
  file_upload ; description Draft.js (focus + selectAllChildren + BackSpace + taper ; hashtags un par un) ;
  radio « Programmer » ; heure : ouvrir le champ, cliquer l'option « 18 » visible (capture), puis JS
  scrollTop=0 sur la colonne des minutes et cliquer « 00 » ; vérifier l'input ; bouton « Programmer ».
- Instagram (pas de programmation web, publier vers 17:57) : Créer > Publication > file_upload sur l'input
  du dialogue (accept video/mp4) > Sélectionner un format > Original > Suivant ×2 > légende > Partager ;
  commentaire via instagram.com/p/<code>/ (recharger pour vérifier).
- Commentaires TikTok : pas d'emoji au début. Si la fenêtre Edge est réduite (éléments « hidden »,
  captures qui expirent), la saisie est perdue : prévenir Noé.
