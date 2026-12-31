# GitHub Actions

Käytä GitHub Actionsia, kun haluat kääntää muuttuneet dokumentit repositoriossa automaattisesti ja avata luoduilla tulosteilla pull requestin.

Aloita tavallisella `GITHUB_TOKEN` määrityksellä, myös organisaation repositorioissa, joissa käytäntö sen sallii. Katso [GitHub Appin määritys](#github-app-setup) kun organisaatiosi edellyttää App-identiteettiä tai tarvitset jatkotyönkulkujen automaattista käynnistämistä.

**Ihmisen tekemät muokkaukset:** nämä työnkulut kääntävät muuttuneet lähdetiedostot uudelleen kokonaisuudessaan ja voivat korvata käännöksiin tehdyt sanamuotomuokkaukset. Tarkista jokainen PR ennen yhdistämistä. Markdown-lohkotason hyväksyttyjen muokkausten säilyttäminen edellyttää mukautettua integrointia seuraavan kanssa: [Python API:n käännöstilan tarjoaja](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Ensimmäinen README-käännös-PR:si

Aloita yhdellä juuritason `README.md` tiedostolla ja yhdellä kohdekielellä. Tämä työnkulku kääntää vain Markdownia, joten Azure AI Visionia ei tarvita.

1. Kopioi [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([katso mallipohja GitHubissa](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) tiedostoon `.github/workflows/translate-readme.yml` repositoriossa, johon haluat tehdä käännöksen, ja tallenna se kyseisen repositorion oletushaaraan. Mallipohja käyttää juuritason Actionia `Azure/co-op-translator@main`, joka asentaa CLI:n samasta lähdeviitteestä. Kiinnitä se tarkistettuun commit-versioon, jotta suoritukset ovat toistettavissa.
2. Avaa **Actions > Käännä README > Suorita työnkulku**, valitse kieli ja jätä valituksi **Vain esikatselu** . Tarkista esikatseluvaiheen token-arvion määrä. Esikatselu ei kutsu mallipalveluntarjoajia, kirjoita käännöksiä eikä luo PR:ää.
3. Lisää yhden [tekstipalveluntarjoajan](#prerequisites)salaisuudet ja ota käyttöön **Salli GitHub Actionsin luoda ja hyväksyä pull requesteja** kohdassa **Asetukset > Actions > Yleiset**. Mallipohja pyytää `contents: write` ja `pull-requests: write` työlleen; kaikkien työnkulkujen oletuskäyttöoikeuksia ei tarvitse muuttaa. Jos organisaation käytäntö estää nämä käyttöoikeudet tai tämän asetuksen, kysy järjestelmänvalvojalta hyväksytystä [GitHub Appista](#github-app-setup).
4. Suorita työnkulku uudelleen siten, että **Vain esikatselu** ei ole valittuna. Työnkulku tekee esikatselun, kääntää ja suorittaa `co-op-review --readme-only`, ja luo tai päivittää käännös-PR:n vasta, kun käännös ja tarkistus onnistuvat. Työnkulun yhteenveto sisältää linkin PR:ään.
5. Tarkista PR:n sanamuodot ja tiedostomuutokset ja yhdistä se sitten, kun olet valmis. Työnkulku ei yhdistä PR:ää automaattisesti.

PR sisältää vain `translations/<language>/README.md` ja sen kielimetatietotiedoston. Lähteen README säilyy muuttumattomana, ja linkit muihin dokumentteihin osoittavat edelleen lähdedokumentteihin. PR:n kuvaus luettelee muuttuneet tiedostot ja rakenteellisen tarkistuksen tulokset. Jos käännös tai tarkistus epäonnistuu, tutki työnkulun yhteenveto ja epäonnistuneen vaiheen lokit; PR:ää ei luoda. Jos muutoksia ei ole, uutta PR:ää ei tarvita.

**Huomautus organisaatioista ja CI:stä:** GitHub App on valinnainen, eikä organisaation omistajuus edellytä sitä. Kun käytössä on `GITHUB_TOKEN`, PR:n avaamiseen, päivittämiseen tai uudelleen avaamiseen liittyvät työnkulut edellyttävät, että kirjoitusoikeudet omaava käyttäjä valitsee asetuksen **Hyväksy työnkulkujen suorittaminen**. Push-työnkulut eivät käynnisty tällä tunnisteella. Katso valvomattomasta jatko-CI:stä [GitHub Appin määritys](#github-app-setup) ja GitHubin [työnkulkujen käynnistämissäännöt](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Edellytykset

Määritä ennen työnkulun luomista käännösajon tarvitsemat tekoälypalvelun salaisuudet.

Tekstin kääntämiseen tarvitaan yksi kielimallipalveluntarjoaja:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`sekä valinnaiset `OPENAI_ORG_ID` ja `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`sekä valinnaiset `ANTHROPIC_BASE_URL`

Kuvien käännöksessä käytetään oletusarvoisesti GPT-6.1 Terraa. [Tarkista siirtymisvaiheet](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) ennen sellaisten työnkulkujen päivittämistä, joista puuttuu `CO_OP_TRANSLATOR_VISION_PROVIDER`. Aseta palveluntarjoaja käännösvaiheen `env` -asetukseen, jos haluat ohittaa oletuksen.

- `azure_document_intelligence` käyttää `AZURE_AI_SERVICE_API_KEY` ja `AZURE_AI_SERVICE_ENDPOINT` salaisuuksia yhdessä tekstipalveluntarjoajan kanssa.
- `azure_openai` (oletusarvo) käyttää yllä olevia Azure OpenAI -salaisuuksia. Aseta `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` mukautettua Terra-käyttöönottoa varten, joka on erillinen chat-mallista.
- `azure_computer_vision` on vanhentunut. Image Analysis 4.0 poistuu käytöstä 25. syyskuuta 2028.

Katso [Määritys](configuration.md) ja [Azure AI:n määritys](azure-ai-setup.md) paikallisen määrityksen tiedot.

## Vakiomääritys

Kun olet kokeillut README-työnkulkua, ota tällä määrityksellä käyttöön repositorion Markdown-tiedostojen kääntäminen useille kielille. Se suorittaa Markdown-tarkistuksen ennen PR:n avaamista eikä edellytä Azure AI Visionia.

### Vaihe 1: Lisää repositorion salaisuudet

Avaa kohderepositoriossa **Asetukset** > **Salaisuudet ja muuttujat** > **Actions**, ja lisää sitten työnkulun käyttämät palveluntarjoajan salaisuudet.

![Valitse Actions-salaisuudet](../../../docs/assets/github-actions/select-setting-action.png)

### Vaihe 2: Ota työnkulun käyttöoikeudet käyttöön

Avaa **Asetukset** > **Actions** > **Yleiset**.

Valitse kohdasta **Työnkulun käyttöoikeudet**:

1. asetus **Salli GitHub Actionsin luoda ja hyväksyä pull requesteja**.
2. Tallenna asetus.

Alla oleva työ pyytää käyttöoikeuksia `contents: write` ja `pull-requests: write` nimenomaisesti. Älä muuta repositorion työnkulkujen oletuskäyttöoikeuksia. Jos organisaation käytäntö estää PR:n luomisen, kysy järjestelmänvalvojalta hyväksytystä [GitHub Appista](#github-app-setup).

### Vaihe 3: Lisää työnkulku

Luo tiedosto `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Muuta `TARGET_LANGUAGES` projektisi tarvitsemiksi kieliksi. Tarkistus käyttää Python API:a vain Markdownin tarkistamiseen, kuten käännösvaihekin. Käännös- tai tarkistusvirhe pysäyttää työn ennen PR:n luomista. Työnkulku ei yhdistä PR:ää automaattisesti. Suurissa repositorioissa lisää `paths:` suodatin kohtaan `on.push` jotta työnkulku suoritetaan vain dokumentaation muuttuessa.

### Valinnainen: muistikirjat ja kuvat

Lisää muistikirjoja varten `-nb` käännöskomentoon ja aseta `notebook=True` tarkistusvaiheessa. Kuvien tekstin kääntämistä varten välitä [palveluntarjoajan valitsin ja vaaditut salaisuudet](#prerequisites) käännösvaiheen `env`-asetukseen, lisää `-img` komentoon ja lisää `translated_images/` PR-vaiheen `add-paths`-asetukseen. Tarkista käännetyt kuvat silmämääräisesti; deterministinen tarkistus ei varmista kuvan tekstin oikeellisuutta eikä kielellistä tarkkuutta.

## GitHub Appin määritys

Käytä hyväksyttyä GitHub Appia, jos organisaatiosi edellyttää App-identiteettiä tai jos luodun PR:n on käynnistettävä jatko-CI ilman `GITHUB_TOKEN` hyväksyntävaihetta. App ei ohita organisaation käytäntöjä; järjestelmänvalvojat hallitsevat edelleen sen asennusta ja käyttöoikeuksia.

### Vaihe 1: Luo tai asenna GitHub App

Käytä organisaation tarjoamaa olemassa olevaa Appia, jos sellainen on saatavilla, tai luo App, jolla on luku- ja/kirjoitusoikeudet kohteeseen **Sisältö** ja **Pull requestit**. Asenna se kohderepositorioon ja hanki tarvittaessa organisaation hyväksyntä.

Tallenna seuraavat tiedot:

- Appin tunnus
- Yksityisen avaimen sisältö

Tallenna ne repositorion salaisuuksina:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Vaihe 2: Luo App-tunniste

Lisää tämä vaihe välittömästi ennen olemassa olevaa pull request -vaihetta. README-mallipohjassa käytä samaa onnistumisehtoa, jotta esikatseluissa ja epäonnistuneissa käännöksissä ei pyydetä App-tunnistetta:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Vaihda sitten vain olemassa olevan pull request -vaiheen `token` syöte arvoon `${{ steps.generate_token.outputs.token }}`. Säilytä sen onnistumisehto, haara, PR:n kuvaus ja `add-paths` muuttumattomina. Tunniste rajataan oletusarvoisesti nykyiseen repositorioon. Jos sovellat vakiomääritystä README-mallipohjan sijaan, jätä yllä oleva `if` pois: kyseinen työnkulku käyttää oletusarvoista onnistumisehtoa, joten tunnisteen luonti ja PR:n luonti suoritetaan vain, kun käännös ja tarkistus onnistuvat.

Katso virallinen [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) asennusta ja tunnisteen käyttöoikeuksia koskevat tiedot.

## Suoritinrajoitukset

GitHubin isännöimillä suorittimilla on työn enimmäiskesto. Suuret repositoriot tai monet kohdekielet voivat ylittää tämän rajan.

Suurissa käännöstehtävissä:

- Käännä vähemmän kieliä suorituskertaa kohti.
- Käytä sisältövalitsimia, kuten `-md`, `-nb`tai `-img`.
- Käytä itse ylläpidettyä suoritinta, jos repositorion koko tai mallin vasteaika tekee isännöidyistä suorittimista epäluotettavia.

## Tarkistaminen CI:ssä

Käytä komentoa `co-op-review` kun pull requestin tulee validoida luodut käännökset kutsumatta LLM- tai Vision-palveluntarjoajia.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` on beta-vaiheessa oleva deterministinen tarkistuskomento. Sen tarkistukset ja tulosteen skeema voivat muuttua, mutta se on suunniteltu turvalliseksi CI:ssä, koska se ei kirjoita tiedostoja eikä kutsu mallipalveluntarjoajia.