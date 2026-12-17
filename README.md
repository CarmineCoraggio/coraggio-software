# Coraggio Software

[Italiano](#italiano) · [English](#english)

## Italiano

Portfolio tecnico statico di Coraggio Software. Include quattro case study, un curriculum web incentrato sul percorso da autodidatta, un profilo con competenze contestualizzate e un laboratorio con scenari di verifica. Le pagine italiane sono nella radice e le corrispondenti inglesi in `en/`.

### Avvio e verifiche

Apri questa cartella in Visual Studio Code. Da terminale, con Python 3:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Apri `http://127.0.0.1:8000/`. Ferma il server con Ctrl+C. Esegui `python tests/site.py` per controllare pagine, lingue, titoli, descrizioni, risorse e frammenti. Per simulare Pages sotto sottopercorso, esegui il server dalla cartella padre e apri il sottopercorso della cartella del progetto. Esegui anche `node tests/theme.cjs` con Node.js per verificare la logica del tema. Da browser controlla il tema dopo ricarica e dopo il passaggio di lingua, la navigazione tramite Tab, il link rapido al contenuto e il layout mobile.

### GitHub Pages

1. Rivedi il curriculum e i recapiti che desideri rendere pubblici. Esegui i due controlli locali e verifica con `git status --short` quali file entreranno nel repository.
2. Se parti da un repository locale senza commit, crea il primo commit sul ramo `main`. Su GitHub crea un repository vuoto, collega il suo URL come `origin` e invia il ramo con `git push -u origin main`. Se hai già un repository, verifica prima il ramo e la destinazione. [Guida al caricamento da Git](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github?platform=windows)
3. In **Settings → Pages**, scegli **Deploy from a branch**, poi **main → /(root)** e **Save**. Apri l’URL mostrato da Pages e prova entrambe le lingue anche partendo dal curriculum e da una scheda interna. I riferimenti relativi e `.nojekyll` supportano il sottopercorso del repository. [Guida a GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

GitHub Pages ospita il curriculum e i case study. La vendita delle app avviene su Google Play. Aggiungi i collegamenti alle schede dello store quando saranno effettivamente pubbliche. [Condizioni di GitHub Pages](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#pages)

### Preparare Google Play

1. Crea e verifica l’account nella Play Console. L’URL del portfolio è un campo facoltativo del profilo sviluppatore pubblico. Per un account organizzazione, verifica a parte i requisiti per il sito dell’organizzazione. [Registrazione](https://support.google.com/googleplay/android-developer/answer/6112435) · [Profilo sviluppatore](https://support.google.com/googleplay/android-developer/answer/9873827) · [Dati richiesti per tipo di account](https://support.google.com/googleplay/android-developer/answer/13628312)
2. Per ciascuna app, prepara una build, la scheda dello store e le dichiarazioni sui dati. La pagina `privacy.html` riguarda il portfolio. Ogni app richiede un’informativa che descriva il suo trattamento dei dati. [Requisiti sui dati degli utenti](https://support.google.com/googleplay/android-developer/answer/10144311)
3. Per un nuovo account personale, pianifica il test chiuso richiesto prima di domandare l’accesso alla produzione. La guida di Google indica almeno 12 tester iscritti per 14 giorni consecutivi per gli account personali creati dopo il 13 novembre 2023. Per vendere un’app, configura il profilo pagamenti e il prezzo in Play Console. [Requisiti dei test](https://support.google.com/googleplay/android-developer/answer/14151465) · [Impostare i prezzi](https://support.google.com/googleplay/android-developer/answer/6334373)

### Modifiche e limiti

Il catalogo commerciale è diventato un portfolio. Sono stati riutilizzati il monogramma, le illustrazioni CSS e il ripristino del tema. Le tre pagine di servizio storiche propongono il laboratorio. Le schede dei tre progetti si basano sulle descrizioni fornite, senza verifica dei sorgenti o delle release. Gli scenari del laboratorio sono procedure di prova, non risultati certificati.

Il curriculum web si basa sul percorso e sui progetti descritti dal titolare. A URL definitivo, aggiorna i riferimenti `hreflang` con URL assoluti e aggiungi URL canonici, metadati `og:url` e sitemap coerenti. Aggiungi screenshot, repository e collegamenti pubblici verificati quando disponibili.

## English

A static technical portfolio for Coraggio Software. It includes four case studies, a web résumé focused on self-directed learning, a profile describing applied skills and a lab with test scenarios. Italian pages live at the root and corresponding English pages are in `en/`.

### Run and verify

Open this folder in Visual Studio Code. Run `python -m http.server 8000 --bind 127.0.0.1` with Python 3 and visit `http://127.0.0.1:8000/`. Stop the server with Ctrl+C. Run `python tests/site.py` to check pages, languages, titles, descriptions, assets and fragments. To simulate a Pages subpath, serve from the parent folder and visit the project folder path. Also run `node tests/theme.cjs` with Node.js to check theme behavior. In a browser, check theme persistence after reload and language changes, keyboard navigation, the skip link and the mobile layout.

### GitHub Pages

1. Review the résumé and the details you want to make public. Run both local checks and use `git status --short` to see which files will be included.
2. If the local repository has no commits, make the first commit on `main`. Create an empty repository on GitHub, add its URL as `origin` and run `git push -u origin main`. For an existing repository, verify the branch and destination first. [Upload an existing local project](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github?platform=windows)
3. Under **Settings → Pages**, select **Deploy from a branch**, then **main → /(root)** and **Save**. Open the reported URL and check both languages from the résumé and a case study. Relative references and `.nojekyll` support static hosting under the repository path. [GitHub Pages guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

GitHub Pages hosts the résumé and case studies. App sales take place on Google Play. Add links to store listings once they are public. [GitHub Pages terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#pages)

### Prepare for Google Play

1. Register and verify the Play Console account. The portfolio URL is an optional field on the public developer profile. For an organization account, check the separate requirements for the organization website. [Registration](https://support.google.com/googleplay/android-developer/answer/6112435) · [Developer profile](https://support.google.com/googleplay/android-developer/answer/9873827) · [Account information requirements](https://support.google.com/googleplay/android-developer/answer/13628312)
2. Prepare a build, store listing and data disclosures for each app. The portfolio’s `privacy.html` describes this website. Each app needs its own policy describing its data practices. [User data requirements](https://support.google.com/googleplay/android-developer/answer/10144311)
3. For a new personal account, plan the required closed test before applying for production access. Google’s guide specifies at least 12 testers opted in for 14 consecutive days for personal accounts created after November 13, 2023. To sell an app, set up a payments profile and pricing in Play Console. [Testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465) · [Set app prices](https://support.google.com/googleplay/android-developer/answer/6334373)

### Changes and limitations

The original catalogue became a technical portfolio. The monogram, CSS illustrations and theme restoration were reused. Legacy service pages direct visitors to the lab. The three external project case studies use supplied descriptions. Their source code and releases still need verification. Lab scenarios describe planned checks.

The web résumé is based on the owner’s description of their learning and projects. Once the public URL is known, use absolute `hreflang` links and add matching canonical URLs, `og:url` metadata and a sitemap. Add verified screenshots, repositories and public links as they become available.
