# Icone di myIcons

[Anteprima interattiva](preview.html) · [SVG pieni](solid/) · [SVG outline](svg/)

Le 4 icone segnate **core** sono già dentro mypgs. Per tutte le altre carica `dist/icons.min.css` dopo il CSS di mypgs: aggiunge il resto del font (stesso nome, `unicode-range` diverso) e dice quale carattere disegna ogni opzione. Le regole di disegno (dimensione, colore, peso, outline, duotone) sono in mypgs.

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
| addressBook | `icon['icon-addressBook']` |  |
| addressCard | `icon['icon-addressCard']` |  |
| alarmClock | `icon['icon-alarmClock']` |  |
| alignCenter | `icon['icon-alignCenter']` |  |
| alignLeft | `icon['icon-alignLeft']` |  |
| alignRight | `icon['icon-alignRight']` |  |
| anchor | `icon['icon-anchor']` |  |
| archive | `icon['icon-archive']` |  |
| armchair | `icon['icon-armchair']` |  |
| arrowDown | `icon['icon-arrowDown']` |  |
| arrowLeft | `icon['icon-arrowLeft']` |  |
| arrowRight | `icon['icon-arrowRight']` |  |
| arrowUp | `icon['icon-arrowUp']` |  |
| arrowUpRight | `icon['icon-arrowUpRight']` |  |
| at | `icon['icon-at']` |  |
| award | `icon['icon-award']` |  |

## B

| Icona | Codice | Note |
| --- | --- | --- |
| baby | `icon['icon-baby']` |  |
| babyCarriage | `icon['icon-babyCarriage']` |  |
| backpack | `icon['icon-backpack']` |  |
| backspace | `icon['icon-backspace']` |  |
| badgeCheck | `icon['icon-badgeCheck']` |  |
| badgeQuestion | `icon['icon-badgeQuestion']` |  |
| bag | `icon['icon-bag']` |  |
| ban | `icon['icon-ban']` |  |
| basketShopping | `icon['icon-basketShopping']` |  |
| battery | `icon['icon-battery']` |  |
| batteryCharging | `icon['icon-batteryCharging']` |  |
| batteryExclamation | `icon['icon-batteryExclamation']` |  |
| batteryFull | `icon['icon-batteryFull']` |  |
| batteryHalf | `icon['icon-batteryHalf']` |  |
| bell | `icon['icon-bell']` |  |
| bellConcierge | `icon['icon-bellConcierge']` |  |
| bellRing | `icon['icon-bellRing']` |  |
| bellSlash | `icon['icon-bellSlash']` |  |
| bicycle | `icon['icon-bicycle']` |  |
| bluetooth | `icon['icon-bluetooth']` |  |
| bolt | `icon['icon-bolt']` |  |
| bone | `icon['icon-bone']` |  |
| book | `icon['icon-book']` |  |
| bookmark | `icon['icon-bookmark']` |  |
| bookOpen | `icon['icon-bookOpen']` |  |
| boombox | `icon['icon-boombox']` |  |
| bowArrow | `icon['icon-bowArrow']` |  |
| box | `icon['icon-box']` |  |
| boxesStacked | `icon['icon-boxesStacked']` |  |
| boxMagnifyingGlass | `icon['icon-boxMagnifyingGlass']` |  |
| boxOpen | `icon['icon-boxOpen']` |  |
| braces | `icon['icon-braces']` |  |
| breadcrumb | `icon['icon-breadcrumb']` |  |
| briefcase | `icon['icon-briefcase']` |  |
| broom | `icon['icon-broom']` |  |
| browser | `icon['icon-browser']` |  |
| bug | `icon['icon-bug']` |  |
| building | `icon['icon-building']` |  |
| buildingColumns | `icon['icon-buildingColumns']` |  |
| buildings | `icon['icon-buildings']` |  |
| burger | `icon['icon-burger']` |  |
| bus | `icon['icon-bus']` |  |

## C

| Icona | Codice | Note |
| --- | --- | --- |
| calculator | `icon['icon-calculator']` |  |
| calendar | `icon['icon-calendar']` |  |
| calendarCheck | `icon['icon-calendarCheck']` |  |
| calendarClock | `icon['icon-calendarClock']` |  |
| calendarDay | `icon['icon-calendarDay']` |  |
| calendarPlus | `icon['icon-calendarPlus']` |  |
| calendarXmark | `icon['icon-calendarXmark']` |  |
| camera | `icon['icon-camera']` |  |
| cameraCctv | `icon['icon-cameraCctv']` |  |
| canvasEdit | `icon['icon-canvasEdit']` |  |
| car | `icon['icon-car']` |  |
| caretDown | `icon['icon-caretDown']` |  |
| caretLeft | `icon['icon-caretLeft']` |  |
| caretRight | `icon['icon-caretRight']` |  |
| caretUp | `icon['icon-caretUp']` |  |
| cart | `icon['icon-cart']` |  |
| chartBar | `icon['icon-chartBar']` |  |
| chartLine | `icon['icon-chartLine']` |  |
| chartPie | `icon['icon-chartPie']` |  |
| chatBubble | `icon['icon-chatBubble']` |  |
| check | `icon['icon-check']` | core |
| checkbox | `icon['icon-checkbox']` |  |
| checkDouble | `icon['icon-checkDouble']` |  |
| cherries | `icon['icon-cherries']` |  |
| chevronDown | `icon['icon-chevronDown']` | core |
| chevronLeft | `icon['icon-chevronLeft']` |  |
| chevronRight | `icon['icon-chevronRight']` |  |
| chevronUp | `icon['icon-chevronUp']` |  |
| circle | `icon['icon-circle']` | core |
| circleCheck | `icon['icon-circleCheck']` |  |
| circleInfo | `icon['icon-circleInfo']` |  |
| circleMinus | `icon['icon-circleMinus']` |  |
| circleNodes | `icon['icon-circleNodes']` |  |
| circlePause | `icon['icon-circlePause']` |  |
| circlePlay | `icon['icon-circlePlay']` |  |
| circlePlus | `icon['icon-circlePlus']` |  |
| circleQuestion | `icon['icon-circleQuestion']` |  |
| circleStop | `icon['icon-circleStop']` |  |
| circleXmark | `icon['icon-circleXmark']` |  |
| clipboard | `icon['icon-clipboard']` |  |
| clipboardCheck | `icon['icon-clipboardCheck']` |  |
| clipboardList | `icon['icon-clipboardList']` |  |
| clock | `icon['icon-clock']` |  |
| close | `icon['icon-close']` | core |
| cloud | `icon['icon-cloud']` |  |
| cloudDownload | `icon['icon-cloudDownload']` |  |
| cloudRain | `icon['icon-cloudRain']` |  |
| cloudSlash | `icon['icon-cloudSlash']` |  |
| cloudUpload | `icon['icon-cloudUpload']` |  |
| code | `icon['icon-code']` |  |
| coins | `icon['icon-coins']` |  |
| columns | `icon['icon-columns']` |  |
| commentDots | `icon['icon-commentDots']` |  |
| comments | `icon['icon-comments']` |  |
| compass | `icon['icon-compass']` |  |
| compress | `icon['icon-compress']` |  |
| cookie | `icon['icon-cookie']` |  |
| copy | `icon['icon-copy']` |  |
| copyright | `icon['icon-copyright']` |  |
| couch | `icon['icon-couch']` |  |
| court | `icon['icon-court']` |  |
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
| dolly | `icon['icon-dolly']` |  |
| doorClosed | `icon['icon-doorClosed']` |  |
| doorOpen | `icon['icon-doorOpen']` |  |
| download | `icon['icon-download']` |  |
| droplet | `icon['icon-droplet']` |  |
| dumbbell | `icon['icon-dumbbell']` |  |

## E

| Icona | Codice | Note |
| --- | --- | --- |
| earth | `icon['icon-earth']` |  |
| ellipsis | `icon['icon-ellipsis']` |  |
| ellipsisVertical | `icon['icon-ellipsisVertical']` |  |
| envelope | `icon['icon-envelope']` |  |
| envelopeOpen | `icon['icon-envelopeOpen']` |  |
| eraser | `icon['icon-eraser']` |  |
| exclamation | `icon['icon-exclamation']` |  |
| expand | `icon['icon-expand']` |  |
| externalLink | `icon['icon-externalLink']` |  |
| eye | `icon['icon-eye']` |  |
| eyeSlash | `icon['icon-eyeSlash']` |  |

## F

| Icona | Codice | Note |
| --- | --- | --- |
| facebook | `icon['icon-facebook']` |  |
| fastForward | `icon['icon-fastForward']` |  |
| file | `icon['icon-file']` |  |
| fileCertificate | `icon['icon-fileCertificate']` |  |
| fileCheck | `icon['icon-fileCheck']` |  |
| fileDown | `icon['icon-fileDown']` |  |
| filePlus | `icon['icon-filePlus']` |  |
| fileSignature | `icon['icon-fileSignature']` |  |
| fileText | `icon['icon-fileText']` |  |
| fileXmark | `icon['icon-fileXmark']` |  |
| film | `icon['icon-film']` |  |
| filter | `icon['icon-filter']` |  |
| filterLines | `icon['icon-filterLines']` |  |
| firstAid | `icon['icon-firstAid']` |  |
| flag | `icon['icon-flag']` |  |
| flask | `icon['icon-flask']` |  |
| flaskVial | `icon['icon-flaskVial']` |  |
| flower | `icon['icon-flower']` |  |
| folder | `icon['icon-folder']` |  |
| folderOpen | `icon['icon-folderOpen']` |  |
| folderPlus | `icon['icon-folderPlus']` |  |
| football | `icon['icon-football']` |  |
| footer | `icon['icon-footer']` |  |
| forklift | `icon['icon-forklift']` |  |
| formEdit | `icon['icon-formEdit']` |  |
| frown | `icon['icon-frown']` |  |

## G

| Icona | Codice | Note |
| --- | --- | --- |
| gamepad | `icon['icon-gamepad']` |  |
| gavel | `icon['icon-gavel']` |  |
| gear | `icon['icon-gear']` |  |
| gift | `icon['icon-gift']` |  |
| gitBranch | `icon['icon-gitBranch']` |  |
| gitCommit | `icon['icon-gitCommit']` |  |
| gitMerge | `icon['icon-gitMerge']` |  |
| gitPullRequest | `icon['icon-gitPullRequest']` |  |
| globe | `icon['icon-globe']` |  |
| graduationCap | `icon['icon-graduationCap']` |  |
| grid | `icon['icon-grid']` |  |
| gridLayout | `icon['icon-gridLayout']` |  |

## H

| Icona | Codice | Note |
| --- | --- | --- |
| hamburger | `icon['icon-hamburger']` |  |
| hamburgerTwo | `icon['icon-hamburgerTwo']` |  |
| hammer | `icon['icon-hammer']` |  |
| handHoldingBox | `icon['icon-handHoldingBox']` |  |
| handHoldingDollar | `icon['icon-handHoldingDollar']` |  |
| handHoldingHand | `icon['icon-handHoldingHand']` |  |
| handHoldingHeart | `icon['icon-handHoldingHeart']` |  |
| handHoldingMedical | `icon['icon-handHoldingMedical']` |  |
| handHoldingSeedling | `icon['icon-handHoldingSeedling']` |  |
| handHoldingStar | `icon['icon-handHoldingStar']` |  |
| handshake | `icon['icon-handshake']` |  |
| handshakeHeart | `icon['icon-handshakeHeart']` |  |
| hashtag | `icon['icon-hashtag']` |  |
| header | `icon['icon-header']` |  |
| headphones | `icon['icon-headphones']` |  |
| headset | `icon['icon-headset']` |  |
| heart | `icon['icon-heart']` |  |
| heartXmark | `icon['icon-heartXmark']` |  |
| history | `icon['icon-history']` |  |
| home | `icon['icon-home']` |  |
| hospital | `icon['icon-hospital']` |  |
| hourglass | `icon['icon-hourglass']` |  |
| houseCrack | `icon['icon-houseCrack']` |  |
| houseUser | `icon['icon-houseUser']` |  |

## I

| Icona | Codice | Note |
| --- | --- | --- |
| icons | `icon['icon-icons']` |  |
| idBadge | `icon['icon-idBadge']` |  |
| idCard | `icon['icon-idCard']` |  |
| image | `icon['icon-image']` |  |
| imagePlus | `icon['icon-imagePlus']` |  |
| images | `icon['icon-images']` |  |
| inbox | `icon['icon-inbox']` |  |
| info | `icon['icon-info']` |  |
| instagram | `icon['icon-instagram']` |  |

## K

| Icona | Codice | Note |
| --- | --- | --- |
| key | `icon['icon-key']` |  |
| keyboard | `icon['icon-keyboard']` |  |

## L

| Icona | Codice | Note |
| --- | --- | --- |
| lamp | `icon['icon-lamp']` |  |
| language | `icon['icon-language']` |  |
| laptop | `icon['icon-laptop']` |  |
| layers | `icon['icon-layers']` |  |
| layout | `icon['icon-layout']` |  |
| leaf | `icon['icon-leaf']` |  |
| lightbulb | `icon['icon-lightbulb']` |  |
| lightbulbSlash | `icon['icon-lightbulbSlash']` |  |
| link | `icon['icon-link']` |  |
| linkedin | `icon['icon-linkedin']` |  |
| linkSlash | `icon['icon-linkSlash']` |  |
| list | `icon['icon-list']` |  |
| locationCrosshairs | `icon['icon-locationCrosshairs']` |  |
| lock | `icon['icon-lock']` |  |
| login | `icon['icon-login']` |  |
| logout | `icon['icon-logout']` |  |
| luggage | `icon['icon-luggage']` |  |

## M

| Icona | Codice | Note |
| --- | --- | --- |
| magnet | `icon['icon-magnet']` |  |
| magnifyingGlass | `icon['icon-magnifyingGlass']` |  |
| map | `icon['icon-map']` |  |
| mapPin | `icon['icon-mapPin']` |  |
| mapPinCheck | `icon['icon-mapPinCheck']` |  |
| mapPinned | `icon['icon-mapPinned']` |  |
| masksTheater | `icon['icon-masksTheater']` |  |
| medal | `icon['icon-medal']` |  |
| messageQuestion | `icon['icon-messageQuestion']` |  |
| microphone | `icon['icon-microphone']` |  |
| microphoneSlash | `icon['icon-microphoneSlash']` |  |
| minus | `icon['icon-minus']` |  |
| mobile | `icon['icon-mobile']` |  |
| modal | `icon['icon-modal']` |  |
| moneyBill | `icon['icon-moneyBill']` |  |
| monitor | `icon['icon-monitor']` |  |
| moon | `icon['icon-moon']` |  |
| motorcycle | `icon['icon-motorcycle']` |  |
| mountain | `icon['icon-mountain']` |  |
| mouse | `icon['icon-mouse']` |  |
| move | `icon['icon-move']` |  |
| music | `icon['icon-music']` |  |

## N

| Icona | Codice | Note |
| --- | --- | --- |
| newspaper | `icon['icon-newspaper']` |  |
| note | `icon['icon-note']` |  |

## O

| Icona | Codice | Note |
| --- | --- | --- |
| octagonXmark | `icon['icon-octagonXmark']` |  |

## P

| Icona | Codice | Note |
| --- | --- | --- |
| paintbrush | `icon['icon-paintbrush']` |  |
| palette | `icon['icon-palette']` |  |
| paperclip | `icon['icon-paperclip']` |  |
| partyPopper | `icon['icon-partyPopper']` |  |
| pause | `icon['icon-pause']` |  |
| paw | `icon['icon-paw']` |  |
| pencil | `icon['icon-pencil']` |  |
| penRuler | `icon['icon-penRuler']` |  |
| people | `icon['icon-people']` |  |
| peopleArrows | `icon['icon-peopleArrows']` |  |
| peopleGroup | `icon['icon-peopleGroup']` |  |
| peopleRoof | `icon['icon-peopleRoof']` |  |
| percent | `icon['icon-percent']` |  |
| person | `icon['icon-person']` |  |
| personCane | `icon['icon-personCane']` |  |
| personRunning | `icon['icon-personRunning']` |  |
| phone | `icon['icon-phone']` |  |
| phoneCall | `icon['icon-phoneCall']` |  |
| piggyBank | `icon['icon-piggyBank']` |  |
| pill | `icon['icon-pill']` |  |
| pin | `icon['icon-pin']` |  |
| pizza | `icon['icon-pizza']` |  |
| play | `icon['icon-play']` |  |
| plug | `icon['icon-plug']` |  |
| plus | `icon['icon-plus']` |  |
| power | `icon['icon-power']` |  |
| prescriptionBottle | `icon['icon-prescriptionBottle']` |  |
| presentation | `icon['icon-presentation']` |  |
| print | `icon['icon-print']` |  |
| pumpMedical | `icon['icon-pumpMedical']` |  |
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
| recycle | `icon['icon-recycle']` |  |
| redo | `icon['icon-redo']` |  |
| refresh | `icon['icon-refresh']` |  |
| reply | `icon['icon-reply']` |  |
| rewind | `icon['icon-rewind']` |  |
| rocket | `icon['icon-rocket']` |  |
| route | `icon['icon-route']` |  |
| ruler | `icon['icon-ruler']` |  |
| rulerAngle | `icon['icon-rulerAngle']` |  |
| rulerStraight | `icon['icon-rulerStraight']` |  |

## S

| Icona | Codice | Note |
| --- | --- | --- |
| satelliteDish | `icon['icon-satelliteDish']` |  |
| save | `icon['icon-save']` |  |
| school | `icon['icon-school']` |  |
| scissors | `icon['icon-scissors']` |  |
| screwdriver | `icon['icon-screwdriver']` |  |
| seedling | `icon['icon-seedling']` |  |
| send | `icon['icon-send']` |  |
| server | `icon['icon-server']` |  |
| share | `icon['icon-share']` |  |
| shield | `icon['icon-shield']` |  |
| shieldCheck | `icon['icon-shieldCheck']` |  |
| shirt | `icon['icon-shirt']` |  |
| shoePrints | `icon['icon-shoePrints']` |  |
| sidebar | `icon['icon-sidebar']` |  |
| signpost | `icon['icon-signpost']` |  |
| sitemap | `icon['icon-sitemap']` |  |
| skipBack | `icon['icon-skipBack']` |  |
| skipForward | `icon['icon-skipForward']` |  |
| sliders | `icon['icon-sliders']` |  |
| smile | `icon['icon-smile']` |  |
| snowflake | `icon['icon-snowflake']` |  |
| solarPanel | `icon['icon-solarPanel']` |  |
| sort | `icon['icon-sort']` |  |
| sortDown | `icon['icon-sortDown']` |  |
| sortUp | `icon['icon-sortUp']` |  |
| sparkle | `icon['icon-sparkle']` |  |
| spinner | `icon['icon-spinner']` |  |
| sprayCan | `icon['icon-sprayCan']` |  |
| squareMinus | `icon['icon-squareMinus']` |  |
| squarePlus | `icon['icon-squarePlus']` |  |
| squareX | `icon['icon-squareX']` |  |
| star | `icon['icon-star']` |  |
| steps | `icon['icon-steps']` |  |
| stop | `icon['icon-stop']` |  |
| stopwatch | `icon['icon-stopwatch']` |  |
| store | `icon['icon-store']` |  |
| summary | `icon['icon-summary']` |  |
| sun | `icon['icon-sun']` |  |
| sunrise | `icon['icon-sunrise']` |  |
| swap | `icon['icon-swap']` |  |

## T

| Icona | Codice | Note |
| --- | --- | --- |
| table | `icon['icon-table']` |  |
| tablet | `icon['icon-tablet']` |  |
| tabSteps | `icon['icon-tabSteps']` |  |
| tag | `icon['icon-tag']` |  |
| tape | `icon['icon-tape']` |  |
| telescope | `icon['icon-telescope']` |  |
| terminal | `icon['icon-terminal']` |  |
| thermometer | `icon['icon-thermometer']` |  |
| ticket | `icon['icon-ticket']` |  |
| toast | `icon['icon-toast']` |  |
| toggleOff | `icon['icon-toggleOff']` |  |
| toggleOn | `icon['icon-toggleOn']` |  |
| trash | `icon['icon-trash']` |  |
| tree | `icon['icon-tree']` |  |
| triangleExclamation | `icon['icon-triangleExclamation']` |  |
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
| userKey | `icon['icon-userKey']` |  |
| userMinus | `icon['icon-userMinus']` |  |
| userPlus | `icon['icon-userPlus']` |  |
| users | `icon['icon-users']` |  |
| userShield | `icon['icon-userShield']` |  |
| userXmark | `icon['icon-userXmark']` |  |
| utensils | `icon['icon-utensils']` |  |

## V

| Icona | Codice | Note |
| --- | --- | --- |
| vector | `icon['icon-vector']` |  |
| video | `icon['icon-video']` |  |
| volleyball | `icon['icon-volleyball']` |  |
| volume | `icon['icon-volume']` |  |
| volumeHigh | `icon['icon-volumeHigh']` |  |
| volumeLow | `icon['icon-volumeLow']` |  |
| volumeMute | `icon['icon-volumeMute']` |  |

## W

| Icona | Codice | Note |
| --- | --- | --- |
| wallet | `icon['icon-wallet']` |  |
| warehouse | `icon['icon-warehouse']` |  |
| washingMachine | `icon['icon-washingMachine']` |  |
| watch | `icon['icon-watch']` |  |
| whatsapp | `icon['icon-whatsapp']` |  |
| wheat | `icon['icon-wheat']` |  |
| wheelchair | `icon['icon-wheelchair']` |  |
| wifi | `icon['icon-wifi']` |  |
| wifiSlash | `icon['icon-wifiSlash']` |  |
| windowTab | `icon['icon-windowTab']` |  |
| windowTabs | `icon['icon-windowTabs']` |  |
| wineBottle | `icon['icon-wineBottle']` |  |
| wrench | `icon['icon-wrench']` |  |

## Z

| Icona | Codice | Note |
| --- | --- | --- |
| zoomIn | `icon['icon-zoomIn']` |  |
| zoomOut | `icon['icon-zoomOut']` |  |
