# IANS.no • Intensiv arbeidsplan 2027

Målet er en rask og oversiktlig inngang til KI, guider og verktøy. Mål etter 1. januar: første omfattende facelift innen 7 dager, deretter oppfølging. Tidligere datovinduer er kontrollpunkter, ikke ventetid. Prioriter dokumenterte feil foran planlagt arbeid. Bruk avgrensede endringer som kan rulles tilbake enkeltvis.

## Første leveranse • 30. desember 2026

- [x] Lag egne WebP-varianter for jordkloden, servere, strømnett og KI-sikkerhet. Behold originalene.
- [x] Test norsk og engelsk forside ved 390 × 844. Norsk bildeforbruk før rulling gikk fra 6,34 til 1,40 MB, engelsk endte på 1,62 MB. Målt som sum unike lokale bildefiler etter 900 ms, uten eksterne tjenester.
- [x] Kontroller publiseringsliste, interne lenker, analysepolicy og testpakker.
- [x] Bekreft at siste produksjonsbygg er ferdig. Kontroller begge forsidene og at miniatyrene ser skarpe ut på mobil og stor skjerm før integrering.

31.12.2026 • Begge språk kontrollert visuelt i Chromium ved 390 × 844 og 1440 × 844. På main e3fc284 var black-bush #52854846479 vellykket og ambitious-flower #52854846408 feilet. Ingen endring i Azure. Før integrering besto python checks/check-live.py alle 18 kontroller på www (10 × 200 med overskrift, begge direktelenker, 8 × 401). Lokalt avvist feil overskrift, 404, manglende reportasjelenke og 200 på privat adresse. Bekreft bildeversjon etter utrulling.

## 31. desember – 2. januar • Publisering

- [x] Finn aktiv versjon for www.ians.no og kartlegg de to Azure-jobbene. Bevar oppsettet. Test de åtte nye adressene mot forventet tittel og HTTP 200. Bekreft at tilgangsbeskyttede sider fortsatt er beskyttet.
- [x] Legg til en gjenbrukbar skrivebeskyttet publiseringskontroll for offentlige sider. Test feil og riktig innhold uten å sende skjemaer.
- [x] Integrer og kontroller bildene i produksjon når køen er avklart.

01.01.2027 • main og arbeidsgrenen var på 81c20f9. Begge forsidene på www ga samme Git-blob som index.html og en/index.html. De fire WebP-filene fra 0c028ab er integrert og levert byte for byte med riktig MIME-type. Dette identifiserer innholdet, ikke hvilken Azure-instans som betjener domenet.

- Utvidet checks/check-live.py fra 18 til 22 GET-kontroller. Begge språk må referere til alle fire bildene. 22/22 besto på www, inkludert ti offentlige sider med forventet H1, begge direktelenker og åtte beskyttede adresser med 401. 30 lokale sjekker besto, også for fjernede referanser, avkortede, forlengede og endrede filer og feil MIME-type.
- Begge Azure-jobbene bruker dist-public og api ved push til main og ved pull requests mot main. ambitious-flower kjører også analysepolicy. Bekreftet black-bush #52854846479 fullført med suksess og ambitious-flower #52854846408 feilet i Build And Deploy. Ingen kjøringer returnert for 81c20f9. Åpent punkt er å bekrefte domenekoblingen og siste jobb-ID ved neste ordinære utrulling. Ingen endring i driftsoppsett.

## 3.–7. januar • Mobil og ytelse

- [x] Plasser lenker til KI-nyheter, Copilot og verktøykatalogen i første mobilskjerm. Behold direktelenken til bryllupsreportasjen.
- [x] Flytt driftsfeltet etter hovedinnholdet og behold kostnadsdialogen. Test begge språk og redusert bevegelse.
- [x] Reduser bildebruken på Om meg fra 12,49 MB mot 2 MB. Bruk små varianter der bilder vises små. Kontroller kvalitet.


### 01.01.2027 • Om meg på norsk og engelsk

- Fem miniatyrer (224 px) og sju tidslinjebilder (1120 px) i WebP. Kun img-kilder endret i om-meg.html og en/om-meg.html. Alle href, inkludert åtte originalbilder per språk, er uendret. publication.json utvidet med 12 filer.
- Lokal Chromium, summerte unike lokale bilder 900 ms etter lasting, uten ekstern trafikk eller analyse. Begge språk ved 390 × 844 gikk fra 12 489 728 til 1 152 954 byte, ved 1440 × 844 fra 17 337 564 til 1 759 978. Med alle bilder lastet gikk begge fra 17 564 038 til 1 986 452 byte. Ingen vannrett overflyt. Alle bilder dekodet. Visuell stikkprøve av tidslinje og miniatyrer på begge skjermbredder.
- Begge forsider, analysepolicy, 2155 referanser, 78 skript og 9 publiseringstester besto. Lokal pakke med 363 filer inkludert 136 HTML-sider. De 14 endrede nettressursene var byteidentiske i pakken. PR #13 flettet til main e7502b4. Begge produksjonsbygg (#53190610402 og #53190610418) besto. På www var begge sider og 12 bilder byteidentiske med testversjonen med HTTP 200 og korrekt MIME-type. 22/22 i check-live.py besto.

### 01.01.2027 • Intensiv facelift – første navigasjonsleveranse

- Begge forsider: fire tydelige snarveier i introduksjonen før kloden (KI-nyheter, Copilot, verktøy og bryllupsreportasjen). Engelsk merker norskspråklige mål. Verktøy går direkte til prosjektlisten. Flyttet kostnadsfeltet etter innholdet; kostnadsdialog og kontakt er bevart. Utvidet hovedlandemerket til å omfatte redaksjonelt innhold. Gjeldende menypunkt har aria-current.
- Forsidespesifikk CSS for lesbare snarveier, romsligere mobilmeny opp til 1000 px og 44 px minimum på meny/bevegelsesknapp. Escape returnerer fokus til menyknappen. Beholdt kloden, miniatyrbilder, bevegelseskontroll og reducerte animasjoner. Ingen endring i tilgang, drift, kostnadsdata eller publiseringsliste.
- Lokal statisk kontroll: python checks/check-home-navigation.py besto for begge språk; node --check på space.js besto. Sammenligning av HTML verifiserte at alle 23 (norsk) og 20 (engelsk) tidligere unike lenkemål er bevart, samt alle 13 bildereferanser per språk, dialoger og skjemafelter. Alle fire snarveismål finnes i eksisterende publiseringsliste. Prosjektfragmentet finnes i begge målfilene.
- Åpent: ekte Chromium-visning og interaksjonskontroll ved 320, 390, 768, 1000, 1024 og 1440 px (nettlesermotoren manglet lokalt). Kontroller første mobilskjerm, vannrett overflyt, menytastatur, redusert bevegelse og kostnadsdialog før integrering. Ikke publisert; behold eksisterende main inntil verifikasjon.

### 01.01.2027 • Nettlesertest og tastaturfokus

- På begge forsider mistet mobilbrukere tastaturfokus når kontaktvinduet ble lukket. assets/ians-space/space.js setter nå fokus på den synlige menyknappen før vinduet åpnes fra mobilmenyen. Oppdatert skriptversjon i index.html og en/index.html. På stor skjerm går fokus tilbake til Kontakt.
- Chromium med lokale publiseringsfiler, uten eksterne kall eller innsending. Norsk og engelsk, normal og redusert bevegelse, bredder 320, 390, 768, 1000, 1024 og 1440 px. Alle 24 kombinasjoner besto. Alle fire snarveier var synlige uten horisontal rulling. Ved 320 × 568 sluttet snarveiene på 529 px (nb) og 556 px (en). Testet menytastatur, fokus etter lukking, dialoger for kontakt og kostnader, bevegelsespause og redusert bevegelse.
- Bestått lokalt før integrering: check-home-navigation.py, JS-syntaks, analysepolicy, 38 Node-tester, 12 lokale KI-tester og publiseringskontroll av 136 HTML-sider med 2 155 lokale referanser. Ingen endringer i skjemaer, tilgang eller kostnadslogikk. PR #11 flettet til main (aa68423). Begge produksjonsbygg besto, black-bush #53169439394 og ambitious-flower #53169439441. Etter utrulling var /, /en/, space.css og space.js på www byteidentiske med testede filer. 22/22 kontroller besto inkludert begge direktelenkene og åtte HTTP 401. Bruk event=push ved oppslag i Actions. Dette bekreftet også begge byggene for 81c20f9 (#52922092145 og #52922092122). Domenets Azure-instans er fortsatt ikke identifisert.

## 8.–14. januar • Tilgjengelighet og design

- [x] Samordne synlig og opplest språkvalg. Test tastaturnavigasjon i brede tabeller.
- [x] Rett kontrast i Academy og tilgjengelige navn i skjemaer. Test åpne og lukkede menyer.
- [x] Rett mobilzoom og navn på skjulte kort i spill uten å avsløre kortverdier.
- [x] Prøv felles toppfelt, knappestil, fokusmarkering og navigasjon på tre sider. Behold lokal identitet.

### 01.01.2027 • Språkvalg og Academy Kids

- assets/js/language.js viser de samme sju valgene og beholder mål og lagring. Knappens tilgjengelige navn starter med synlig språkkode og har lokal instruks. Sentrerte menyen, ga den rulling på lave skjermer og økte kontrasten på språkkodene.
- I lokal Chromium ved 320 × 568 gikk menyen utenfor skjermen på 12 av 12 sider før og 0 etter (sju SameieNett-sider og fem forsider). Testet åpning med Enter, Tab til første valg og Escape tilbake til knappen. Axe-utslag for avvik mellom synlig og tilgjengelig navn gikk fra 12 til 0. I academy/index.html økte kontrasten på Academy Kids fra 3,37 til 6,01 mot hvitt.
- Begge forsider besto check-home-navigation.py. Analysepolicy og JS-syntaks besto. Brede tabeller, øvrige skjemaer og fysisk mobil gjenstår. Ved 1440 × 568 besto også alle 12 menytester. Lokal publiseringspakke med 136 HTML-sider samsvarer med begge endrede filer. 2155 referanser, 78 skript og tre regresjonstester besto. PR #12 flettet til main 04dd04f etter to godkjente bygg. Begge produksjonsbygg (#53183307014 og #53183307062) besto. www.ians.no leverte byteidentisk Academy-side og språkfil både med og uten versjonsparameter. Alle 22 sjekker i check-live.py besto, inkludert KI-reportasjen, Copilot og åtte forventede 401-svar.

### 01.01.2027 • Tastatur i SameieNett og feltnavn i to verktøy

- Begge tabellene på alle sju språk i SameieNett har nå tastaturfokus, navn fra eksisterende lokal overskrift og synlig fokusmarkering i assets/sameienett.css. I tools/chess-arena og tools/quiz-studio er fire og seks faste felt koblet til synlige etiketter. Ingen endringer i databehandling eller skript.
- Lokal Chromium ved 390 og 1440 × 844 på ni sider. Axe-reglene scrollable-region-focusable, label og select-name gikk fra 19 til 0 utslag på mobil og fra 5 til 0 på stor skjerm. Tab, Shift+Tab og fokusmarkering testet på alle 14 tabellområder på begge bredder. Pil høyre rullet 14 av 14 ved 390 px. Ingen trengte horisontal rulling ved 1440 px. Alle ti etikettkoblinger verifisert i DOM.
- Begge forsider, analysepolicy, 2155 referanser, 78 skript og ni publiseringstester besto. Ti filer samsvarte med lokal publiseringspakke. Øvrige skjemaer og dynamiske quizfelt gjenstår. PR #14 flettet til main 7260dfb. Begge produksjonsbygg (#53197410075 og #53197410078) besto. På www var ni sider og stilarket med og uten versjonsparameter byteidentiske med testversjonen med HTTP 200. 22/22 i check-live.py besto.

### 01.01.2027 • Quiz Studio – redigering med tastatur

- I tools/quiz-studio/index.html har dynamiske felt og sletteknapper fått navn med spørsmålsnummer. Radioknappen har eget klikkfelt og navn som følger svarteksten. Synlig fokus beholdes ved typebytte, og flyttes til et logisk felt ved tillegg og sletting. Ingen endring i lagring eller eksportformat.
- Lokal Chromium med fem flervalgsspørsmål ved 320, 390 og 1440 × 844. Axe i spørsmålslisten gikk fra 25 label- og 5 select-name-utslag til 0 per bredde. Også button-name og label-content-name-mismatch besto. Testet piltast, tre spørsmålstyper, redigering med spesialtegn, tillegg, sletting til tom liste og nedlasting av TXT, CSV og JSON. Verifiserte spørsmålstekst i alle tre og riktig svar i JSON. Ingen horisontal overflyt i testen. Fysisk skjermleser ikke testet.
- Begge forsider, analysepolicy, 2155 referanser, 78 skript og ni publiseringstester besto. Quiz-filen samsvarte med lokal publiseringspakke. PR #15 flettet til main b664b50. Begge produksjonsbygg (#53204736550 og #53204736563) besto. På www var /tools/quiz-studio/ og /tools/quiz-studio/index.html byteidentiske med testversjonen med HTTP 200. 22/22 i check-live.py besto.

### 01.01.2027 • Mobilzoom og spill

- Fjernet zoomsperre i Memory Grid, Block Grid, Moto Run, Neon Snake og Orbit Defender. Tillater tofingerzoom på spilleflaten. Block Grid ignorerer sekundær peker ved dragstart og har navngitt brettgruppe. Mørkere startknapp i Moto Run. Memory Grid har 16 faste posisjonsnavn, synlig tastaturfokus og statusfelt. Navnene røper ikke sekvensen.
- Chromium med simulert tofingerbevegelse ved 390 × 844 ga skala 1 før og 5 etter på alle fem. Axe-reglene meta-viewport, button-name, aria-prohibited-attr og color-contrast gikk fra 23 til 0 utslag på mobil. Også null ved 1440 × 844 etter endringen. Testet start, dragstart og slipp i Block Grid, samt en komplett Memory Grid-runde med Enter, 40 poeng og nullstilling. Alle navn var uendret under visning og etter spill. Fysisk telefon og skjermleser ikke testet.
- Forsiden på begge språk, analysepolicy, 2155 referanser, 78 skript og ni publiseringstester besto. Fem filer samsvarte med lokal publiseringspakke. PR #16 flettet til main 58ef705. Begge produksjonsbygg (#53211852879 og #53211852884) besto. På www var alle fem spillsider byteidentiske med testversjonen med HTTP 200. 22/22 i check-live.py besto.

### 02.01.2027 • Felles navigasjon i de tre første KI-reportasjene

- ki-smallville.html, ki-project-sid.html og ki-sosiale-normer.html deler assets/ki-serie.css via publication.json. Beholdt illustrasjoner og artikkeltekst. La til hoppelenke, navngitte menyer, felles knapper og synlig tastaturfokus.
- Chromium ved 320, 390 og 1440 px. Antall navigasjonslenker med høyde minst 44 px gikk fra henholdsvis 6, 4 og 3 til 12 av 12 ved alle bredder. Hoppelenke og neste reportasje fungerte, ingen horisontal overflyt eller automatiske axe-utslag. Ingen fysisk mobiltest.
- Lokal bygging, navigasjon, analysepolicy, 2161 lokale referanser og 9 sikkerhetstester besto. PR #18 integrert i main (048046e). Begge bygg besto før og etter fletting. Alle tre HTML-filer og stilarket svarte HTTP 200 og var byteidentiske med testede filer på www.ians.no. 23/23 driftskontroller besto.

### 02.01.2027 • Academy Kids og offentlig skjema for årshjul

- Mørkere blå bakgrunn på knapper i academy/kids/index.html og family/{index,foreldre,personvern}.html. I sameie-aarshjul-tilgang.html er de fire synlige etikettene koblet til feltene. Feltet utenfor skjermen har fått en instruks for skjermlesere. Skript og tilgang er uendret.
- Chromium ved 320, 390 og 1440 px, uten innsending. Per bredde gikk axe fra 10 kontrastutslag og 3 etikettutslag til null på de fem sidene. Klikk på etikett fokuserte rett felt for 4 av 4 mot 0 av 4 før. Ikke testet fysisk mobil eller innlogget visning. Feltene i det skjermede årshjulet gjenstår.
- Forsidenavigasjon, analysepolicy, 2161 referanser, bygg og ni sikkerhetstester besto lokalt. PR #19 integrert i main (6251ddd). Begge bygg besto før og etter fletting. Fem filer og to mappeadresser på www.ians.no svarte HTTP 200 med byteidentisk innhold. 23/23 driftskontroller besto.

### 02.01.2027 • Årshjul og etterkontroll av menyer

- sameie-aarshjul/index.html fikk ni eksplisitte etikettkoblinger og lysere tekst for tomme perioder. Skript uendret. Ingen innsending, innlogging eller bruk av lagrede data.
- Lokal Chromium ved 320, 390 og 1440 px. Per bredde gikk axe fra 12 til 0 utslag for heldag og 14 til 0 med klokkeslett. Alle ni etiketter fokuserte riktig felt. Vis/skjul for tid og varsling besto. Begge forsider beholdt bryllupslenken, synlig skrivebordsmeny og mobilmeny med Enter, Escape og fokusretur.
- Forsidenavigasjon, analysepolicy, 2161 referanser, bygg og ni sikkerhetstester besto. Avslutter punktet for registrerte skjemafunn, Academy og menyer. Dynamiske vedlikeholdsfelt med data og fysisk mobil er ikke testet. PR #20 integrert i main (de7eaaa). Begge bygg besto før og etter fletting. 23/23 driftskontroller besto. Både mappe og index.html ga HTTP 401 som forventet uten innlogging. Publisert innhold bak innlogging er ikke kontrollert visuelt.

## 15.–21. januar • Innhold og søk

- [x] Samle kildelenker, datoer og relaterte artikler i KI-serien. Bekreft kildene før innhold endres.
- [x] Oppdater nettstedskartet med bekreftede offentlige artikler. Behold noindex og eksisterende tilgangsvalg.
- [x] Kontroller språkbytte, brutte lenker, metadata og duplikate titler. Skill verktøy fra prosjekter.
- [x] Vurder de 36 adressene uten målt vei fra forsiden. Ikke eksponer tekniske eller interne sider.

### 02.01.2027 • Nettstedskart for KI-serien

- sitemap.xml økt fra 44 til 51 unike adresser. La til KI-oversikten og seks tilknyttede artikler, inkludert bryllupsreportasjen. Alle sju var i publiseringslisten og offentlig tilgjengelige med HTTP 200, samsvarende kanonisk URL og uten noindex i HTML eller HTTP-hoder. Alle tidligere oppføringer beholdt. Ingen endringer i robots.txt, tilgang eller artikler.
- checks/check-live.py utvidet fra 22 til 23 kontroller med sammenligning av publisert XML mot lokal fil, unike adresser og dekning av serien. Sjekker også kanoniske adresser og indekseringsdirektiver for de sju sidene. Lokale negative tester avviste gammel XML, ugyldig XML, duplikater, manglende adresser, feil canonical, noindex, none og HTTP 401 for offentlige artikler.
- Begge forsider, analysepolicy, 2155 referanser, 78 skript og ni publiseringstester besto. Nettstedskartet samsvarte med lokal pakke. PR #17 flettet til main 1285914. Begge produksjonsbygg (#53219064312 og #53219064329) besto. På ians.no og www.ians.no var sitemap.xml byteidentisk med testversjonen med HTTP 200. 23/23 i check-live.py besto. Faktisk indeksering hos søkemotorer er ikke målt.

### 02.01.2027 • Felles navigasjon i hele serien om KI-agenter

- ki-project-vend.html, ki-kompilator.html og ki-bryllup.html bruker nå assets/ki-serie.css, med hoppelenke, navngitte menyer og synlig fokus. Hovedinnhold, illustrasjoner, skript og tidligere lenkemål er identiske. Samlet HTML-størrelse gikk fra 16 524 til 10 905 byte før komprimering, uten stilarket.
- Chromium ved 320, 390, 901 og 1440 px. På de tre endrede sidene økte antall navigasjonslenker på minst 44 px i høyden fra 4, 3, 2 og 2 til 12 av 12. Hele serien besto med 24 av 24 per bredde, hopp til hovedinnhold med tastatur, videre navigasjon, ingen vannrett overflyt og ingen axe-utslag. Fysisk mobil ikke testet.
- Begge forsider, analysepolicy, 2167 lokale referanser, bygg og ni sikkerhetstester besto. PR #21 integrert i main (0a0ad07). Begge bygg besto før og etter fletting. Alle tre endrede sider, stilarket, index.html og ki-uten-avknapp.html ga HTTP 200 med identiske filer på www.ians.no. Direktelenken er bevart. 23/23 driftskontroller besto.

### 02.01.2027 • Deling av KI-serien og norsk beskrivelse

- ki-agenter.html og de seks reportasjene fikk Open Graph-tittel, beskrivelse, nettadresse, språk, type og eksisterende IANS-bilde. ai-infrastruktur.html fikk norsk beskrivelse for søk og deling. Uendret innhold etter head.
- 51 adresser i sitemap.xml har unike titler. Antallet med både og:title og og:description økte fra 44 til 51. Dupliserte beskrivelser gikk fra ett par til null. Blant alle 136 HTML-filer gjenstår to tittelpar under tools/onedrive-organizer og 25 filer uten beskrivelse. Vurder formål og synlighet før endring.
- Chromium ved 320, 390 og 1440 px bekreftet metadata for åtte sider og språkbytte begge veier med #kraft på infrastruktursiden. Forsider, analysepolicy, 2167 referanser, bygg og ni sikkerhetstester besto. Eksterne delingstjenesters visning er ikke testet. PR #22 integrert i main (3ec6c90). Begge bygg besto før og etter fletting. Åtte endrede sider, engelsk infrastrukturside, delingsbilde og index.html ga HTTP 200 med byteidentiske filer på www.ians.no. 23/23 driftskontroller besto.

### 02.01.2027 • Tydeligere oppgaver i OneDrive-verktøyet

- I tools/onedrive-organizer fikk workspace.html og index-legacy.html egne titler. Den gamle startsiden forklarer nå veien videre. cleanup, download, duplicates, explore, media og scan har hver sin beskrivelse, delingstekst og knappetekst. Alle skript, lenkemål, robots-direktiver og advarsler om filendringer er bevart. Ingen nye innganger fra forsiden.
- 136 HTML-filer kontrollert. To par like titler før, ingen etter. Seks identiske beskrivelser er nå unike. Antall filer uten beskrivelse gikk fra 25 til 24. Tekniske og skjermede sider vurderes separat.
- Lokal Chromium ved 320, 390 og 1440 px. Åtte unike titler og 18 av 18 tastaturtester til riktig arbeidsadresse med fokusparameter. Ingen vannrett overflyt på de sju inngangssidene. Eksterne skriptfiler blokkert i testen. Ingen innlogging eller arbeid med OneDrive-data. Forsider, analysepolicy, 2167 referanser, bygg og ni sikkerhetstester besto. PR #23 integrert i main (47d4d9f). Begge bygg besto før og etter fletting. Alle åtte endrede sider, index.html, copilot.html og ki-bryllup.html ga HTTP 200 med byteidentiske filer på www.ians.no. 23/23 driftskontroller besto.

### 02.01.2027 • Språkvalg og diagram på mobil

- Vurderte 24 sider uten beskrivelse. 21 har noindex, de øvrige er diagnostikk, nullstilling og videresending. Lot alle stå uten nye metadata og innganger.
- plattformen.html på norsk og engelsk har språkknapper med navn som starter med synlig kode. Diagrammet følger leseretningen nedover på smalere skjermer og kan fokuseres med tastatur. På begge teknologi-med-ansvar.html er introduksjonen navngitt med sidens overskrift. Den engelske siden har fått norsk navn på språklenken til norsk.
- Lokal Chromium ved 320, 390, 768, 1101 og 1440 px. 20 av 20 språkbytter med Enter besto, inkludert #kraft på plattformsidene. Ved 390 px gikk diagrammets horisontale overflyt fra 360 px på norsk og 367 px på engelsk til null. EN-knappen gikk fra 35 × 30 til 44 × 44 px. Ingen axe-utslag på de fire sidene ved 390 og 1440 px. Ingen fysisk mobiltest.
- Forsider, analysepolicy, 2167 lokale referanser, bygg og ni sikkerhetstester besto. PR #24 integrert i main (4a58354). Begge bygg besto før og etter fletting. Fire endrede sider, index.html, copilot.html og ki-bryllup.html ga HTTP 200 med byteidentiske filer på www.ians.no. 23/23 driftskontroller besto.

### 02.01.2027 • Verktøy og prosjekter

- Etter kontrollene i PR #22–24 er siste del av punktet utført. Begge språk har nå to grupper med egne snarveier i stedet for én liste. Seks verktøy og tretten prosjekter beholder alle opprinnelige lenkemål og inngangen #prosjekter.
- Lokal Chromium ved 320, 390 og 1440 px på begge språk. Alle 12 snarveier flyttet tastaturfokus til overskriften og Tab videre til første kort. Ingen vannrett overflyt eller automatiske axe-funn. Forsider, analysepolicy, 2171 lokale referanser, bygg og ni sikkerhetstester besto. PR #25 integrert i main (fc4ef48). Begge bygg besto før og etter fletting. Begge prosjektoversikter, begge forsider, copilot.html og ki-bryllup.html ga HTTP 200 med byteidentiske filer på www.ians.no. 23/23 driftskontroller besto.

### 02.01.2027 • Veier fra forsiden

- Vurdert alle 36 fra sideregisteret 30.12. Fire offentlige forklaringssider om SameieNett fikk lenker fra arkitekturavsnittet (0 → 4). Veien går via Prosjekter og norsk SameieNett. Alle fire målsidene ga HTTP 200 før endringen.
- Ingen nye menyoppføringer for de øvrige 32. Elleve språkvarianter (fem forsider og seks SameieNett) håndteres særskilt ved språkvalg. To omdirigeringer og seks administrasjons-/driftssider trenger ingen ny offentlig inngang. Ett kurs beholder eksisterende tilgangsflyt. Ti OneDrive-sider og to Money Planner-sider tilhører verktøyene. Dette er en klassifisering av utgangspunktet, ikke en ny telling av utilgjengelige sider.
- Chromium 320, 390 og 1440 px. 12/12 tastaturrunder til forklaring og tilbake til #arkitektur. Minst 44 px lenkehøyde, ingen vannrett overflyt på oversikten eller axe-funn i avsnittet. Forsider, analysepolicy, 2175 lokale referanser, bygg og ni sikkerhetstester besto. PR #26 integrert i main (e7b941c). Begge bygg besto før og etter fletting. Ni filer inkludert SameieNett, alle fire målsider, forsiden, Copilot og KI-reportasjen ga HTTP 200 med byteidentisk innhold på www.ians.no. 23/23 driftskontroller besto.

### 02.01.2027 • Kilder i agentserien

- ki-agenter.html#kilder samler seks hovedkilder med dato og lenke til hver reportasjes kildedel. Alle seks har fått et relatert lesetips og retur til listen. Ingen endring i forsiden eller artiklenes brødtekst.
- Kontrollert første innsendingsdato på arXiv for Smallville og Project Sid, publiseringsdato hos Science Advances, Anthropic (to) og OpenAI. Reuters-direktelenken kunne ikke åpnes i søkeverktøyet. Beholdt den og lagt til kontrollert gjengivelse hos MarketScreener datert 24.12.2026.
- Chromium ved 320, 390 og 1440 px. 18/18 tastaturrunder med samsvar i dato og kildeadresse, ingen vannrett overflyt eller axe-funn på de sju sidene. Forsider, analysepolicy, 2194 lokale referanser, bygg og ni sikkerhetstester besto. PR #27 integrert i main (35cc94b). Begge bygg besto før og etter fletting. Alle sju endrede sider, index.html og copilot.html ga HTTP 200 med byteidentiske filer på www.ians.no. 23/23 driftskontroller besto.

## 22.–29. januar • Utrulling og etterkontroll

- [x] Utvid testede komponenter gruppevis og følg opp uferdige punkter.
- [x] Gjenta HTTP-, bilde-, mobil- og tilgjengelighetskontroll av oppdatert publiseringsliste. Sammenlign med utgangspunktet på 136 sider, 8 manglende adresser og 39 sider med automatiske utslag.
- [x] Lever sluttstatus med resultater, åpne punkter og anbefalt neste runde.

### 02.01.2027 • Etterkontroll av publiseringslisten

- Før endring var alle 136 adresser på nett som forventet. HTTP 200 gikk fra 120 til 128, HTTP 404 fra 8 til 0 og HTTP 401 var uendret på 8. Alle åtte tidligere manglende sider var med i KI-serien eller Copilot.
- Lokal Chromium ved 390 og 1440 px viste ingen vannrett sideoverflyt på 136 sider. Alle 147 lokale bildeforekomster med kilde kunne dekodes. Axe ved 390 px med WCAG 2.0/2.1 A og AA, samme tre videresendinger unntatt som i desember, viste utslag på 15 sider mot opprinnelig 39.
- Fjernet 15 innganger til det private konseptet fra dk, fi, is, se og tl samt tilhørende lenkeskript. Beholdt alle andre lenkemål, klokke, språkvelger og separat løsning. Ingen endring av tilgang. Fem språkforsider gikk fra fem sider med navneavvik til null ved hver av 320, 390 og 1440 px.
- La til alternativ tekst for bildevalget i middagsplanleggeren. Lokal forhåndsvisning og tømming med syntetisk bilde besto ved alle tre bredder uten opplasting. Forsider, analysepolicy, 2179 lokale referanser, bygg og ti tester besto. PR #28 integrert i main (56c8f92). Begge bygg besto før og etter fletting. Seks endrede sider, forsiden, Copilot og KI-reportasjen ga HTTP 200 med byteidentisk innhold på www.ians.no, også via mappeadressene. 23/23 driftskontroller besto.
- Etter endring på alle 136 lokalt var det fortsatt 147 av 147 dekodede bildeforekomster, ingen manglende alt-attributter i startvisningen og ingen vannrett sideoverflyt ved 390 og 1440 px. Automatiske axe-funn gikk fra 39 via 15 til 10 sider. Følg opp kontrast og tastatur på ios-27, iphone-compare, fire SameieNett-forklaringer, to Money Planner- og to OneDrive-sider. Ikke testet på fysisk mobil eller med innlogging.

### 02.01.2027 • Tastatur i SameieNett og iPhone-sammenligningen

- Fire forklaringssider i SameieNett har fått statuspanel med inaktiv lukket tilstand, større lukkeknapp, rulling ved lav skjermhøyde og fokusretur. På distribusjonssiden fikk fire svitsjer egne knapper adskilt fra de 32 portene. Tidslinjen og tabellen på iphone-compare.html kan fokuseres og rulles med piltast.
- Chromium ved 320 × 480, 390 × 844 og 1440 × 844. 147 av 147 tastaturtester av åpning, lukking og fokusretur besto, i tillegg til seks museklikkprøver og piltast ved overflyt. Axe WCAG 2.0/2.1 A og AA på de fem sidene ved 390 px gikk fra fem sider med utslag til null. Heller ingen utslag ved de andre breddene eller i testede åpne paneler. Forsider, analysepolicy, 2179 lokale referanser, bygg og ni sikkerhetstester besto. PR #29 integrert i main (57313a0). Begge bygg besto før og etter fletting. De fem endrede sidene, forsiden, Copilot og KI-reportasjen ga HTTP 200 med byteidentisk innhold på www.ians.no. 23/23 driftskontroller besto.
- Fem sider med kontrastfunn fra gjennomgangen gjenstår. Ingen fysisk mobil- eller skjermlesertest.

### 02.01.2027 • Kontrast og samlet etterkontroll

- Seks fargeverdier i ios-27.html, Money Planner (report.html og assets/css/styles.css) og OneDrive (command-center-v31.css og styles.css). De 14 kontrastutslagene ved 390 px er borte. Kontrast for hvit tekst på den blå kartleggingsknappen gikk fra 3,72 til 5,57 mot 1. Ingen skript, tilgang eller lagring endret.
- Alle fem berørte sider besto axe og breddekontroll ved 320, 390 og 1440 px. Ny lokal Chromium-kontroll av 136 HTML-filer ved 390 × 844 med axe WCAG 2.0/2.1 A og AA ga ingen automatiske utslag. Som i grunnmålingen holdes tre videresendinger utenfor sammenligningen av 133 sider. Begge forsider, analysepolicy, 2179 lokale referanser, bygg og ni sikkerhetstester besto. PR #30 flettet til main (60fa21d). Begge bygg besto før og etter fletting. Alle 11 kontrollerte filer på www.ians.no var byteidentiske med testversjonen. 23 av 23 driftskontroller besto.

## Sluttrapport 2. januar 2027

Alle 21 planpunkter er utført. Publisert versjon er 60fa21d. Sluttlogg lagret på arbeidsgrenen uten nytt produksjonsbygg.

| Kontroll | Før | Etter |
|---|---:|---:|
| HTTP 200 av 136 adresser | 120 | 128 |
| HTTP 404 | 8 | 0 |
| Forventet HTTP 401 | 8 | 8 |
| Sider med automatiske tilgjengelighetsfunn av 133 | 39 | 0 |
| Norske forsidebilder før rulling på mobil | 6,34 MB | 1,40 MB |
| Om meg på mobil, begge språk | 12,49 MB | 1,15 MB |

Alle 128 offentlige HTML-svar samsvarte med lokale filer etter fjerning av ytre blanktegn. Samme åtte adresser krevde innlogging. KI-reportasjens direktelenke og Copilot er bekreftet. Bildemålene er lokale filer lastet etter 900 ms ved 390 × 844, uten eksterne tjenester. Målingen for Om meg er fra PR #13. Den norske forsiden ble målt på nytt etter siste endringer.

Arbeidet omfatter lettere bilder, tydeligere navigasjon, språkvalg, tastaturbetjening, skjemaetiketter og kontrast. KI-serien har seks daterte hovedkilder og lesetips. Verktøy og prosjekter har separate innganger. Private snarveier er tatt ut av fem språkforsider.

### Åpne punkter og anbefalt oppfølging

- Automatiske tester dekker ikke alle brukssituasjoner. Prioriter fysisk mobil, VoiceOver og NVDA i menyer, skjemaer og paneler. Test innloggede arbeidsflyter med egne testdata før videre endringer.
- Kontroller Reuters-direktelenken på nytt ved neste kilderevisjon. Gjengivelsen hos MarketScreener er verifisert.
- Gjenta driftskontrollen og de samme bildemålingene etter større publiseringer. Behold originaler og tilgangsgrenser.

## Daglig arbeidsmåte

Les status og fersk main først. Før logg på arbeidsgrenen med dato, berørte filer, utførte kontroller og status. Skill testet lokalt, integrert og bekreftet på nett. Hold igjen nye produksjonsbygg ved kø. Ikke overskriv parallelle endringer. Bruk alltid siste felles grunnlag. Ingen endringer i tilgang, innlogging, driftshemmeligheter eller utgifter. Ved blokkering velges neste uavhengige oppgave.
