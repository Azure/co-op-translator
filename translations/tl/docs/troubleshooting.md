# Pag-troubleshoot

Gamitin ang pahinang ito kapag hindi inaasahang nagtagumpay ang isang translation run, pumalya habang kino-configure, o gumawa ng output na kailangang suriin.

## Magsimula rito

1. Patakbuhin muna ang isang nakatuong command, gaya ng `translate -l "ko" -md`.
2. Idagdag ang `-d` para sa mga debug log sa console.
3. Idagdag ang `-s` upang i-save ang mga debug log sa `<root-dir>/logs/`.
4. Patakbuhin ang `co-op-review` pagkatapos ng pagsasalin upang suriin ang pagiging bago, estruktura, at mga lokal na link.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Mga Error sa Configuration

### Walang Provider ng Language Model

Error:

```text
No language model configuration found.
```

Ayusin:

- I-configure ang Azure OpenAI, OpenAI, o Anthropic.
- Tiyaking nasa environment kung saan pinapatakbo ang command ang mga variable.
- Para sa lokal na paggamit, ilagay ang mga ito sa `.env` sa root ng proyekto.

Tingnan ang [Configuration](configuration.md).

### Babala sa pagreretiro ng Image Analysis

Nangangahulugan ang babala na gumagamit ang pagsasalin ng larawan ng Azure Vision Image Analysis 4.0. Ititigil na ito ng Microsoft sa Setyembre 25, 2028. Maaaring magpatuloy ang mga kasalukuyang tawag hanggang sa pagreretiro nito. [Pumili ng kapalit](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) sa iyong lokal na environment at mga workflow ng CI.

### Walang kredensyal para sa provider ng larawan

- Para sa Document Intelligence Read, itakda ang `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` at `AZURE_AI_SERVICE_ENDPOINT`.
- Para sa default na provider na GPT-6.1 Terra, tingnan ang mga kredensyal at deployment ng Azure OpenAI. Kung wala ang deployment, tiyakin ang `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` sa naka-configure na resource.
- Para magsalin lamang ng teksto, gamitin ang `-md`, `-nb` o pareho.

### Di-wastong Key o Endpoint

Maaaring kabilang sa mga sintomas ang `401`, mga error sa pahintulot na may nakatagong detalye, o mga error sa pag-access sa endpoint.

Ayusin:

- Tiyaking sa iisang Azure resource kabilang ang key at ang endpoint.
- Tiyaking sinusuportahan ng resource ang napiling provider ng larawan kapag ginagamit ang `-img`.
- Tiyaking tumutugma ang pangalan ng Azure OpenAI deployment at bersyon ng API sa iyong deployment.
- Patakbuhin nang may mga debug log: `translate -l "ko" -md -d -s`.

## Walang Na-translate na File

Mga karaniwang sanhi:

- Hindi tugma ang mga napiling flag sa iyong mga file.
- Mayroon nang mga isinaling file.
- Nasa mga hindi isinasamang direktoryo ang mga source file.
- Mula sa maling root ng proyekto pinapatakbo ang command.

Mga pagsusuri:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Gamitin ang `--root-dir` kapag pinapatakbo ang command sa labas ng root ng proyekto.

## Hindi Inaasahang Gawi ng Link

Nakadepende ang muling pagsulat ng link sa mga napiling uri ng content:

- `-nb` kasama: maaaring tumuro ang mga link ng notebook sa mga isinaling notebook.
- `-nb` hindi kasama: maaaring patuloy na tumuro sa mga source notebook ang mga link ng notebook.
- `-img` kasama: maaaring tumuro ang mga link ng larawan sa mga isinaling larawan.
- `-img` hindi kasama: maaaring patuloy na tumuro sa mga source na larawan ang mga link ng larawan.

Patakbuhin ang buong pagsasalin ng content kapag dapat unahin ng lahat ng panloob na link ang mga isinaling output:

```bash
translate -l "ko" -md -nb -img
```

Magsagawa ng pagsusuri sa mga link pagkatapos magsalin:

```bash
co-op-review -l "ko"
```

## Mga Isyu sa Pag-render ng Markdown

Kung mali ang pag-render ng isinaling Markdown:

- Tiyaking nagsisimula at nagtatapos sa `---`.
- Tiyaking magkapareho ang bilang ng mga code fence sa source at isinaling file.
- Patakbuhin ang `co-op-review` upang matukoy ang mga karaniwang isyu sa estruktura.
- Muling isalin ang partikular na file kung nasira ang output.

```bash
co-op-review -l "ko" --format github
```

## Tumakbo ang GitHub Action pero Walang Nabuong Pull Request

Kung `peter-evans/create-pull-request` ay nag-uulat na hindi nauuna ang branch sa base, walang nahanap na file na dapat i-commit ang workflow.

Mga posibleng sanhi:

- Walang pagbabagong ginawa ang translation run.
- `.gitignore` hindi isinasama ang `translations/`, `translated_images/`, o mga isinaling notebook.
- `add-paths` hindi tumutugma sa mga direktoryo kung saan nalikha ang output.
- Maagang huminto ang hakbang ng pagsasalin.

Mga pag-aayos:

1. Tiyaking may mga nalikhang file sa `translations/` o `translated_images/`.
2. Tiyaking hindi binabalewala ng `.gitignore` ang mga nalikhang output.
3. Gumamit ng magkatugmang `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Pansamantalang magdagdag ng mga debug flag sa command ng pagsasalin:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Tiyaking kasama sa mga pahintulot ng workflow ang:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Kalidad ng Pagsasalin

Maaaring kailanganing suriin ng tao ang mga machine translation. Gamitin ang `evaluate` kung nais mo lamang ng pang-eksperimentong pagmamarka ng kalidad at mga workflow ng pag-aayos para sa mababang kumpiyansa.

!!! warning "Pang-eksperimento"
    `evaluate` maaaring gumamit ng mga pagsusuring batay sa panuntunan at LLM, at maaaring magbago ang modelo nito sa pagmamarka at ang gawi ng metadata. Huwag itong isama sa mga kinakailangang CI gate maliban kung handa ang iyong workflow sa mga pagbabago.

Para sa mga deterministikong pagsusuri sa CI, gamitin ang `co-op-review` sa halip.