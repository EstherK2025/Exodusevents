# Direction artistique — « sites cinématiques »

> Décision d'Esther (Lady K), décembre 2026 : **c'est dans cette direction que
> l'on travaille désormais**, pour le site d'Exodus Events Agency comme pour les
> sites livrés aux clients et le contenu des réseaux sociaux.

## En trois mots (selon Lady K)

**Très fraîche · jeune, Gen Z · exceptionnelle.**

- *Fraîche* : du mouvement partout, des couleurs vives sur fond sombre, rien de figé.
- *Gen Z* : codes TikTok (mots géants, texte cinétique, sous-titres mot par mot, phrases courtes, ton direct), mais **jamais enfantin** : on garde l'expertise (verre dépoli, code, rigueur) pour rassurer une entreprise ou une école.
- *Exceptionnelle* : chaque page doit provoquer un « wow » dès la première seconde ; zéro modèle copié-collé.

## Lady K

Toujours **la vraie photo d'Esther** (`public/assets/lady-k.jpg`), jamais un
personnage dessiné ou animé.

## Les 5 références (vidéos TikTok envoyées)

| # | Créateur | Ce qu'on en retient |
|---|----------|---------------------|
| 1 | andromis.fr — « Voici un SaaS à 3 500 € » | Tableau de bord en **verre dépoli** (glassmorphism), fond sombre chaud corail. Étapes titrées : *La pièce s'allume* (révélation en cercle `clip-path`), *Du verre dépoli*, *Tout se transforme* (graphiques animés), *⌘K c'est trouvé*, *Tout est animé*, *En temps réel*, *Un clic, une couleur* (thèmes). Le code s'écrit sous la maquette. Fin : « 100 % sur mesure ». |
| 2 | weblove — « cinematic website / parallax » | Sites immobiliers **cinématiques** : héros plein écran avec image en parallaxe, titres géants (« FIND »), mots qui défilent (*Buy / Sell / Rent*), transitions au défilement. |
| 3 | webforge6 — « Client paid $3800 » (Velysorne) | Site produit où **chaque section change de couleur** (orange, jaune, vert, bleu), mot géant en arrière-plan (*SOFTEN, HYDRATE, RADIANT, FRESH*), produit au centre, version téléphone identique. |
| 4 | fraxbit | Héros sombres avec **lumière d'ambiance** (rouge, ambre, bleu), mise en page éditoriale, gros titres (*THE FUTURE IS NOW, ADVENTURE*). |
| 5 | net.pilot — « Upgrade your website » | Héros **3D / vidéo** : une forme liquide qui se transforme en voiture. Noir et blanc, très premium, une seule phrase courte. |

## Principes pour nos sites

1. **Sombre et lumineux** : fonds presque noirs, une lumière colorée qui « allume » la page.
2. **Le défilement raconte une histoire** : sections épinglées (`position: sticky`), objets qui s'ouvrent, tournent, changent de couleur.
3. **Typographie géante** (Anton) + accents en italique (Instrument Serif), mots géants en arrière-plan.
4. **Verre dépoli** pour les cartes (`backdrop-filter: blur()`), bordures fines lumineuses.
5. **Une couleur par scène** pour guider l'œil.
6. **Toujours parfait sur téléphone**, et respect de `prefers-reduced-motion`.
7. Pas d'émojis : icônes dessinées (SVG).

## Où c'est appliqué

- Accueil : `src/pages/index.html` et `src/pages/en.html`
- Styles : `public/assets/cine.css` — interactions : `public/assets/cine.js`
