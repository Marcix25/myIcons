# Icone di myIcons

[Anteprima interattiva](preview.html) · [SVG pieni](solid/) · [SVG outline](svg/)

Le 14 icone segnate **core** sono già dentro mypgs. Per tutte le altre carica `dist/icons.min.css` dopo il CSS di mypgs: aggiunge il resto del font (stesso nome, `unicode-range` diverso) e dice quale carattere disegna ogni opzione. Le regole di disegno (dimensione, colore, peso, outline, duotone) sono in mypgs.

```html
<link rel="stylesheet" href="node_modules/mypgs/dist/css/index.min.css">
<link rel="stylesheet" href="node_modules/@marcix/myicons/dist/icons.min.css">

<i pgs="icon['icon-star']" aria-hidden="true"></i>
<i pgs="icon['icon-star','iconSolid']" aria-hidden="true"></i>
<i pgs="icon['icon-star','iconDuotone']" aria-hidden="true"></i>
```

Le tre varianti usano lo stesso carattere. Per `'iconDuotone'` il CSS sovrappone il riempimento (`::before`, FILL 1) e il contorno (`::after`, FILL 0). Le variabili si possono impostare sull’icona, su un contenitore o su `:root`.

```css
[pgs*="'iconDuotone'"] {
  --icon-color: #182962;
  --icon-duotone-color: #ff9800;
  --icon-duotone-opacity: .75;
}
```

Il secondo colore predefinito segue il contorno. L’opacità del riempimento accetta valori da 0 a 1 o percentuali e parte da 0.32. Il contorno mantiene la propria opacità. L’asse nativo TONE del font rimane disponibile per la resa monocromatica fissa.

Lo spessore è uguale per tutte le icone e non segue il testo: `--icon-weight`, da 100 a 900 sull’asse `wght`, 500 di base in mypgs (400 è il tratto di 2px di Lucide). Per le icone senza opzioni puoi anche impostare `--icon-fill: 0` (outline, il predefinito) oppure `1` (pieno, come `iconSolid`). Il cambio di disegno avviene a 0.5. Il duotone ha precedenza su outline. Su segni aperti l’effetto è più sottile.

```css
[pgs*="'icon-star'"] {
  font-size: 32px;
  --icon-weight: 650;
  color: #182962;
}
```

Sono disponibili anche `--icon-size` e `--icon-color`. Per pulsanti con la sola icona assegna un nome accessibile al pulsante, ad esempio `aria-label="Preferiti"`. Se il sito usa una Content Security Policy, il font incorporato richiede `data:` in `font-src`.

La cartella `svg/` contiene i disegni di partenza. Ogni build rigenera `solid/` a partire da questi SVG. Le regole di `scripts/solid.py` riempiono le sagome, ritagliano i dettagli interni e ispessiscono i tratti aperti. Per modificare un’icona intervieni sull’originale o sulla sua regola, perché la build sovrascrive i file in `solid/`.

Per rigenerare gli SVG pieni, la tavola `myIcons-solid.svg`, il CSS e l’anteprima, installa le dipendenze in un ambiente Python con `python3 -m pip install -r scripts/requirements.txt` ed esegui `npm run build` (`scripts/build.py`, poi `scripts/package_icons.py`, che divide il font in `dist/`). Dopo, in mypgs, `npm run icons:sync`.

Indice: [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [Z](#z)

## A

| Icona | Codice | Note |
| --- | --- | --- |
| alignCenter | `icon['icon-alignCenter']` |  |
| alignLeft | `icon['icon-alignLeft']` |  |
| alignRight | `icon['icon-alignRight']` |  |
| anchor | `icon['icon-anchor']` |  |
| archive | `icon['icon-archive']` |  |
| arrowDown | `icon['icon-arrowDown']` |  |
| arrowLeft | `icon['icon-arrowLeft']` |  |
| arrowRight | `icon['icon-arrowRight']` |  |
| arrowUp | `icon['icon-arrowUp']` |  |
| at | `icon['icon-at']` |  |

## B

| Icona | Codice | Note |
| --- | --- | --- |
| backspace | `icon['icon-backspace']` |  |
| bag | `icon['icon-bag']` |  |
| ban | `icon['icon-ban']` |  |
| battery | `icon['icon-battery']` |  |
| batteryCharging | `icon['icon-batteryCharging']` |  |
| batteryFull | `icon['icon-batteryFull']` |  |
| batteryHalf | `icon['icon-batteryHalf']` |  |
| bell | `icon['icon-bell']` |  |
| bellSlash | `icon['icon-bellSlash']` |  |
| bluetooth | `icon['icon-bluetooth']` |  |
| bolt | `icon['icon-bolt']` |  |
| book | `icon['icon-book']` |  |
| bookmark | `icon['icon-bookmark']` |  |
| bookOpen | `icon['icon-bookOpen']` |  |
| braces | `icon['icon-braces']` |  |
| breadcrumb | `icon['icon-breadcrumb']` |  |
| briefcase | `icon['icon-briefcase']` |  |
| browser | `icon['icon-browser']` |  |
| bug | `icon['icon-bug']` |  |
| building | `icon['icon-building']` |  |
| bus | `icon['icon-bus']` |  |

## C

| Icona | Codice | Note |
| --- | --- | --- |
| calculator | `icon['icon-calculator']` |  |
| calendar | `icon['icon-calendar']` |  |
| calendarCheck | `icon['icon-calendarCheck']` |  |
| calendarPlus | `icon['icon-calendarPlus']` |  |
| calendarXmark | `icon['icon-calendarXmark']` |  |
| camera | `icon['icon-camera']` |  |
| canvasEdit | `icon['icon-canvasEdit']` |  |
| car | `icon['icon-car']` |  |
| caretDown | `icon['icon-caretDown']` |  |
| caretLeft | `icon['icon-caretLeft']` |  |
| caretRight | `icon['icon-caretRight']` |  |
| caretUp | `icon['icon-caretUp']` |  |
| cart | `icon['icon-cart']` |  |
| chartBar | `icon['icon-chartBar']` |  |
| chatBubble | `icon['icon-chatBubble']` |  |
| check | `icon['icon-check']` | core |
| checkbox | `icon['icon-checkbox']` |  |
| checkDouble | `icon['icon-checkDouble']` |  |
| chevronDown | `icon['icon-chevronDown']` | core |
| chevronLeft | `icon['icon-chevronLeft']` |  |
| chevronRight | `icon['icon-chevronRight']` |  |
| chevronUp | `icon['icon-chevronUp']` |  |
| circle | `icon['icon-circle']` | core |
| circleCheck | `icon['icon-circleCheck']` | core |
| circleInfo | `icon['icon-circleInfo']` | core |
| circleMinus | `icon['icon-circleMinus']` |  |
| circlePause | `icon['icon-circlePause']` |  |
| circlePlay | `icon['icon-circlePlay']` |  |
| circlePlus | `icon['icon-circlePlus']` |  |
| circleQuestion | `icon['icon-circleQuestion']` |  |
| circleStop | `icon['icon-circleStop']` |  |
| circleXmark | `icon['icon-circleXmark']` | core |
| clipboard | `icon['icon-clipboard']` |  |
| clipboardCheck | `icon['icon-clipboardCheck']` |  |
| clipboardList | `icon['icon-clipboardList']` |  |
| clock | `icon['icon-clock']` |  |
| close | `icon['icon-close']` | core |
| cloud | `icon['icon-cloud']` |  |
| cloudDownload | `icon['icon-cloudDownload']` |  |
| cloudRain | `icon['icon-cloudRain']` |  |
| cloudUpload | `icon['icon-cloudUpload']` |  |
| code | `icon['icon-code']` |  |
| columns | `icon['icon-columns']` |  |
| compass | `icon['icon-compass']` |  |
| compress | `icon['icon-compress']` |  |
| cookie | `icon['icon-cookie']` |  |
| copy | `icon['icon-copy']` |  |
| cpu | `icon['icon-cpu']` |  |
| creditCard | `icon['icon-creditCard']` |  |
| crown | `icon['icon-crown']` |  |
| cube | `icon['icon-cube']` |  |
| cup | `icon['icon-cup']` |  |

## D

| Icona | Codice | Note |
| --- | --- | --- |
| database | `icon['icon-database']` |  |
| diamond | `icon['icon-diamond']` |  |
| dice | `icon['icon-dice']` |  |
| download | `icon['icon-download']` |  |
| droplet | `icon['icon-droplet']` |  |
| dumbbell | `icon['icon-dumbbell']` |  |

## E

| Icona | Codice | Note |
| --- | --- | --- |
| ellipsis | `icon['icon-ellipsis']` |  |
| ellipsisVertical | `icon['icon-ellipsisVertical']` |  |
| envelope | `icon['icon-envelope']` |  |
| eraser | `icon['icon-eraser']` |  |
| expand | `icon['icon-expand']` |  |
| externalLink | `icon['icon-externalLink']` |  |
| eye | `icon['icon-eye']` |  |
| eyeSlash | `icon['icon-eyeSlash']` |  |

## F

| Icona | Codice | Note |
| --- | --- | --- |
| fastForward | `icon['icon-fastForward']` |  |
| file | `icon['icon-file']` |  |
| fileCheck | `icon['icon-fileCheck']` |  |
| filePlus | `icon['icon-filePlus']` |  |
| fileText | `icon['icon-fileText']` |  |
| film | `icon['icon-film']` |  |
| filter | `icon['icon-filter']` |  |
| filterLines | `icon['icon-filterLines']` |  |
| firstAid | `icon['icon-firstAid']` |  |
| flag | `icon['icon-flag']` |  |
| flower | `icon['icon-flower']` |  |
| folder | `icon['icon-folder']` |  |
| folderOpen | `icon['icon-folderOpen']` |  |
| folderPlus | `icon['icon-folderPlus']` |  |
| footer | `icon['icon-footer']` |  |
| formEdit | `icon['icon-formEdit']` |  |

## G

| Icona | Codice | Note |
| --- | --- | --- |
| gamepad | `icon['icon-gamepad']` |  |
| gear | `icon['icon-gear']` |  |
| gift | `icon['icon-gift']` |  |
| gitBranch | `icon['icon-gitBranch']` |  |
| gitCommit | `icon['icon-gitCommit']` |  |
| gitMerge | `icon['icon-gitMerge']` |  |
| gitPullRequest | `icon['icon-gitPullRequest']` |  |
| globe | `icon['icon-globe']` |  |
| grid | `icon['icon-grid']` |  |
| gridLayout | `icon['icon-gridLayout']` |  |

## H

| Icona | Codice | Note |
| --- | --- | --- |
| hamburger | `icon['icon-hamburger']` | core |
| hamburgerTwo | `icon['icon-hamburgerTwo']` | core |
| hashtag | `icon['icon-hashtag']` |  |
| header | `icon['icon-header']` |  |
| headphones | `icon['icon-headphones']` |  |
| heart | `icon['icon-heart']` |  |
| history | `icon['icon-history']` |  |
| home | `icon['icon-home']` |  |
| hourglass | `icon['icon-hourglass']` |  |

## I

| Icona | Codice | Note |
| --- | --- | --- |
| icons | `icon['icon-icons']` |  |
| idCard | `icon['icon-idCard']` |  |
| image | `icon['icon-image']` |  |
| images | `icon['icon-images']` |  |
| inbox | `icon['icon-inbox']` |  |

## K

| Icona | Codice | Note |
| --- | --- | --- |
| key | `icon['icon-key']` |  |
| keyboard | `icon['icon-keyboard']` |  |

## L

| Icona | Codice | Note |
| --- | --- | --- |
| language | `icon['icon-language']` |  |
| laptop | `icon['icon-laptop']` |  |
| layers | `icon['icon-layers']` |  |
| layout | `icon['icon-layout']` |  |
| leaf | `icon['icon-leaf']` |  |
| lightbulb | `icon['icon-lightbulb']` |  |
| link | `icon['icon-link']` |  |
| linkSlash | `icon['icon-linkSlash']` |  |
| list | `icon['icon-list']` |  |
| locationCrosshairs | `icon['icon-locationCrosshairs']` |  |
| lock | `icon['icon-lock']` |  |
| login | `icon['icon-login']` |  |
| logout | `icon['icon-logout']` |  |

## M

| Icona | Codice | Note |
| --- | --- | --- |
| magnet | `icon['icon-magnet']` |  |
| magnifyingGlass | `icon['icon-magnifyingGlass']` | core |
| map | `icon['icon-map']` |  |
| mapPin | `icon['icon-mapPin']` |  |
| medal | `icon['icon-medal']` |  |
| microphone | `icon['icon-microphone']` |  |
| microphoneSlash | `icon['icon-microphoneSlash']` |  |
| minus | `icon['icon-minus']` |  |
| mobile | `icon['icon-mobile']` |  |
| modal | `icon['icon-modal']` |  |
| monitor | `icon['icon-monitor']` |  |
| moon | `icon['icon-moon']` | core |
| mountain | `icon['icon-mountain']` |  |
| mouse | `icon['icon-mouse']` |  |
| move | `icon['icon-move']` |  |
| music | `icon['icon-music']` |  |

## N

| Icona | Codice | Note |
| --- | --- | --- |
| newspaper | `icon['icon-newspaper']` |  |
| note | `icon['icon-note']` |  |

## P

| Icona | Codice | Note |
| --- | --- | --- |
| palette | `icon['icon-palette']` |  |
| paperclip | `icon['icon-paperclip']` |  |
| pause | `icon['icon-pause']` |  |
| paw | `icon['icon-paw']` |  |
| pencil | `icon['icon-pencil']` |  |
| percent | `icon['icon-percent']` |  |
| phone | `icon['icon-phone']` |  |
| phoneCall | `icon['icon-phoneCall']` |  |
| pill | `icon['icon-pill']` |  |
| pin | `icon['icon-pin']` |  |
| pizza | `icon['icon-pizza']` |  |
| play | `icon['icon-play']` |  |
| plug | `icon['icon-plug']` |  |
| plus | `icon['icon-plus']` |  |
| power | `icon['icon-power']` |  |
| print | `icon['icon-print']` |  |
| puzzle | `icon['icon-puzzle']` |  |

## Q

| Icona | Codice | Note |
| --- | --- | --- |
| quote | `icon['icon-quote']` |  |

## R

| Icona | Codice | Note |
| --- | --- | --- |
| radio | `icon['icon-radio']` |  |
| receipt | `icon['icon-receipt']` |  |
| redo | `icon['icon-redo']` |  |
| refresh | `icon['icon-refresh']` |  |
| reply | `icon['icon-reply']` |  |
| rewind | `icon['icon-rewind']` |  |
| rocket | `icon['icon-rocket']` |  |
| ruler | `icon['icon-ruler']` |  |
| rulerAngle | `icon['icon-rulerAngle']` |  |
| rulerStraight | `icon['icon-rulerStraight']` |  |

## S

| Icona | Codice | Note |
| --- | --- | --- |
| save | `icon['icon-save']` |  |
| scissors | `icon['icon-scissors']` |  |
| send | `icon['icon-send']` |  |
| server | `icon['icon-server']` |  |
| share | `icon['icon-share']` |  |
| shield | `icon['icon-shield']` |  |
| sidebar | `icon['icon-sidebar']` |  |
| signpost | `icon['icon-signpost']` |  |
| skipBack | `icon['icon-skipBack']` |  |
| skipForward | `icon['icon-skipForward']` |  |
| sliders | `icon['icon-sliders']` |  |
| smile | `icon['icon-smile']` |  |
| snowflake | `icon['icon-snowflake']` |  |
| sort | `icon['icon-sort']` |  |
| sortDown | `icon['icon-sortDown']` |  |
| sortUp | `icon['icon-sortUp']` |  |
| sparkle | `icon['icon-sparkle']` |  |
| squareMinus | `icon['icon-squareMinus']` |  |
| squarePlus | `icon['icon-squarePlus']` |  |
| squareX | `icon['icon-squareX']` |  |
| star | `icon['icon-star']` | core |
| steps | `icon['icon-steps']` |  |
| stop | `icon['icon-stop']` |  |
| stopwatch | `icon['icon-stopwatch']` |  |
| store | `icon['icon-store']` |  |
| summary | `icon['icon-summary']` |  |
| sun | `icon['icon-sun']` | core |
| swap | `icon['icon-swap']` |  |

## T

| Icona | Codice | Note |
| --- | --- | --- |
| table | `icon['icon-table']` |  |
| tablet | `icon['icon-tablet']` |  |
| tabSteps | `icon['icon-tabSteps']` |  |
| tag | `icon['icon-tag']` |  |
| terminal | `icon['icon-terminal']` |  |
| thermometer | `icon['icon-thermometer']` |  |
| ticket | `icon['icon-ticket']` |  |
| toast | `icon['icon-toast']` |  |
| toggleOff | `icon['icon-toggleOff']` |  |
| toggleOn | `icon['icon-toggleOn']` |  |
| trash | `icon['icon-trash']` |  |
| tree | `icon['icon-tree']` |  |
| triangleExclamation | `icon['icon-triangleExclamation']` | core |
| trophy | `icon['icon-trophy']` |  |
| truck | `icon['icon-truck']` |  |
| tv | `icon['icon-tv']` |  |
| typography | `icon['icon-typography']` |  |

## U

| Icona | Codice | Note |
| --- | --- | --- |
| umbrella | `icon['icon-umbrella']` |  |
| undo | `icon['icon-undo']` |  |
| unlock | `icon['icon-unlock']` |  |
| upload | `icon['icon-upload']` |  |
| user | `icon['icon-user']` |  |
| userCheck | `icon['icon-userCheck']` |  |
| userGear | `icon['icon-userGear']` |  |
| userMinus | `icon['icon-userMinus']` |  |
| userPlus | `icon['icon-userPlus']` |  |
| users | `icon['icon-users']` |  |
| userXmark | `icon['icon-userXmark']` |  |

## V

| Icona | Codice | Note |
| --- | --- | --- |
| vector | `icon['icon-vector']` |  |
| video | `icon['icon-video']` |  |
| volume | `icon['icon-volume']` |  |
| volumeHigh | `icon['icon-volumeHigh']` |  |
| volumeLow | `icon['icon-volumeLow']` |  |
| volumeMute | `icon['icon-volumeMute']` |  |

## W

| Icona | Codice | Note |
| --- | --- | --- |
| wallet | `icon['icon-wallet']` |  |
| watch | `icon['icon-watch']` |  |
| wifi | `icon['icon-wifi']` |  |
| wifiSlash | `icon['icon-wifiSlash']` |  |
| windowTab | `icon['icon-windowTab']` |  |
| windowTabs | `icon['icon-windowTabs']` |  |

## Z

| Icona | Codice | Note |
| --- | --- | --- |
| zoomIn | `icon['icon-zoomIn']` |  |
| zoomOut | `icon['icon-zoomOut']` |  |
