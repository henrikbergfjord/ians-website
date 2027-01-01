# IANS.no • Arbeidsplan for 30 dager

Målet er en rask og oversiktlig inngang til KI, guider og verktøy. Datoene er arbeidsvinduer. Prioriter dokumenterte feil foran planlagt arbeid. Bruk avgrensede endringer som kan rulles tilbake enkeltvis.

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

- [ ] Plasser lenker til KI-nyheter, Copilot og verktøykatalogen i første mobilskjerm. Behold direktelenken til bryllupsreportasjen.
- [ ] Flytt driftsfeltet etter hovedinnholdet og behold kostnadsdialogen. Test begge språk og redusert bevegelse.
- [ ] Reduser bildebruken på Om meg fra 12,49 MB mot 2 MB. Bruk små varianter der bilder vises små. Kontroller kvalitet.

## 8.–14. januar • Tilgjengelighet og design

- [ ] Samordne synlig og opplest språkvalg. Test tastaturnavigasjon i brede tabeller.
- [ ] Rett kontrast i Academy og tilgjengelige navn i skjemaer. Test åpne og lukkede menyer.
- [ ] Rett mobilzoom og navn på skjulte kort i spill uten å avsløre kortverdier.
- [ ] Prøv felles toppfelt, knappestil, fokusmarkering og navigasjon på tre sider. Behold lokal identitet.

## 15.–21. januar • Innhold og søk

- [ ] Samle kildelenker, datoer og relaterte artikler i KI-serien. Bekreft kildene før innhold endres.
- [ ] Oppdater nettstedskartet med bekreftede offentlige artikler. Behold noindex og eksisterende tilgangsvalg.
- [ ] Kontroller språkbytte, brutte lenker, metadata og duplikate titler. Skill verktøy fra prosjekter.
- [ ] Vurder de 36 adressene uten målt vei fra forsiden. Ikke eksponer tekniske eller interne sider.

## 22.–29. januar • Utrulling og etterkontroll

- [ ] Utvid testede komponenter gruppevis og følg opp uferdige punkter.
- [ ] Gjenta HTTP-, bilde-, mobil- og tilgjengelighetskontroll av oppdatert publiseringsliste. Sammenlign med utgangspunktet på 136 sider, 8 manglende adresser og 39 sider med automatiske utslag.
- [ ] Lever sluttstatus med resultater, åpne punkter og anbefalt neste runde.

## Daglig arbeidsmåte

Les status og fersk main først. Før logg på arbeidsgrenen med dato, berørte filer, utførte kontroller og status. Skill testet lokalt, integrert og bekreftet på nett. Hold igjen nye produksjonsbygg ved kø. Ikke overskriv parallelle endringer. Bruk alltid siste felles grunnlag. Ingen endringer i tilgang, innlogging, driftshemmeligheter eller utgifter. Ved blokkering velges neste uavhengige oppgave.
