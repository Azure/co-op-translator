# Isalin, i-edit, at suriin ang isang maliit na proyekto

Magsimula sa dalawang maiikling Markdown file at isang target na wika. Makikita mo kung saan isinusulat ang mga salin, ano ang nangyayari kapag nagbago ang source, at kung paano suriin ang resulta.

## Mga naitalang resulta

Isinagawa ang halimbawa noong Setyembre 19, 2026 gamit ang Co-op Translator 0.21.0 at Azure OpenAI (`gpt-5-mini`). Isinagawa ang mga hindi binagong CLI command sa pamamagitan ng Click `CliRunner` gamit ang binuong wheel at mga umiiral na Python dependency.

| Hakbang | Resulta |
| --- | --- |
| Preview | Exit 0; walang hiniling na pagsasalin ng modelo |
| Paunang pagsasalin | Exit 0; 27.36 segundo |
| Paunang pagsusuri | Exit 0 |
| I-edit ang README at suriin | Exit 1; may natukoy na lipas nang salin |
| I-update ang salin | Exit 0; 22.17 segundo |
| Pagsusuri pagkatapos ng pag-update | Exit 0; walang error o babala |
| Gabay na hindi binago | Magkapareho ang mga byte bago at pagkatapos ng pag-update sa README |
| Patakbuhin muli | Exit 0; magkapareho ang mga hash para sa lahat ng file ng salin |

Mga sukat ito ng mga indibidwal na pagtakbo, hindi mga garantiya sa performance. Hindi kasama ang oras ng pag-setup; hindi sinukat ang pagsingil ng provider. Kahit hindi nagbago ang isang pagtakbo, maaari pa rin itong magsagawa ng pagsusuri sa kalusugan ng provider.

Suriin ang [paunang salin](../../../docs/assets/demo/before.txt), [na-update na salin](../../../docs/assets/demo/after.txt), [kumpletong diff ng salin](../../../docs/assets/demo/update.diff), [lipas nang pagsusuri](../../../docs/assets/demo/review-stale.txt), [panghuling pagsusuri](../../../docs/assets/demo/review-after.txt), at [mga detalye ng pagtakbo](../../../docs/assets/demo/results.json). Maaaring mabago ng pagsasalin ng buong file ang iba pang pananalita, gaya ng ipinapakita ng nakuhang diff. Nananatili sa parehong text artifact ang nabuong disclaimer.

Mahalaga pa rin ang pagsusuri ng tao: ginagamit ng nakuhang update ang `[사용 가이드](guide.md)을`; ang partikulang Koreano ay dapat maging `[사용 가이드](guide.md)를`. Pinananatili ng mga text artifact ang output na ito nang buo sa halip na ipakita ang isang inedit na salin bilang output ng modelo. Pumapasa ang structural review sa kabila ng problemang ito sa pananalita.

## 1. Maghanda ng maliit na folder

Gumamit ng Python 3.11–3.14 at ng [pag-set up ng virtual environment](configuration.md#local-runtime-setup). Ginagaya ng pin sa ibaba ang naitalang halimbawang 0.21.0; hindi ito ang inirerekomendang bersyon para sa bagong proyekto. Para sa bagong setup, sundin ang gabay sa configuration. [Mga workflow ng agent](agents.md) nangangailangan ng 0.22.0 o mas bago.

Para ulitin ang halimbawang ito, i-install ang naitalang bersyon nito:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

I-download ang [README.txt](../../../docs/assets/demo/README.txt) at [guide.txt](../../../docs/assets/demo/guide.txt) sa folder na ito, at i-save ang mga ito bilang `README.md` at `guide.md`. Mga kathang-isip na dokumento ng proyekto ang mga ito; hindi kailangan ang pag-install ng application.

Kasama sa README ang isang code block at link papunta sa `guide.md`. Ganito ang huling pangungusap nito:

```text
Notes are saved locally.
```

Itago lamang ang dalawang source document na ito sa folder na ito. Isagawa ang lahat ng sumusunod na command sa loob ng `translation-demo` at gumagana ang mga ito sa Bash at PowerShell.

## 2. I-preview nang walang mga credential

```bash
translate -l "ko" -md --dry-run
```

Tinatantiya ng preview ang gawaing pagsasalin nang hindi tumatawag sa modelo o nagsusulat ng mga salin. Hindi katumbas ng pagtatantya ng token ang singil sa billing. Dapat matukoy ng unang pagtakbo na bagong gawain ang dalawang Markdown file.

## 3. Pumili ng provider at magsalin

I-configure ang isang provider gamit ang [gabay sa configuration](configuration.md): Azure OpenAI, OpenAI, o Anthropic. Hindi nangangailangan ng Azure account ang pagsasalin ng text gamit ang OpenAI at Anthropic. Hindi kailangan ang mga serbisyo ng image para sa halimbawang ito.

Kung gagamit ka ng lokal na `.env` file, idagdag ang `.env` sa `.gitignore`ng folder na ito. Ginagamit ng mga tawag sa pagsasalin ang account mo sa provider at maaaring may singil.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Buksan ang `translations/ko/README.md` at `translations/ko/guide.md`. Suriin ang pananalitang Koreano, ang code block, at ang link mula sa isinaling README patungo sa isinaling gabay. Nag-iiba ang pananalita ng output depende sa modelo.

`co-op-review` sinusuri ang pagiging napapanahon, estruktura, at mga lokal na link. Hindi ginagarantiyahan ng pumapasang resulta ang katumpakang pangwika. Lutasin ang anumang naiulat na error bago magpatuloy.

Itala ang matagumpay na baseline gamit ang Git ((i-configure muna ang pagkakakilanlan mo sa Git kung kinakailangan)):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Baguhin ang source

Sa `README.md`, palitan ang `Notes are saved locally.` ng:

```text
Notes are saved locally as Markdown files.
```

Iwanang `guide.md` hindi binago. Pagkatapos, patakbuhin:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Dapat iulat ng pagsusuri na lipas na ang salin ng README at hindi matagumpay na magtapos. Ito ang inaasahang pansamantalang estado. Dapat matukoy ng preview ang gawaing kailangang gawin para sa binagong README.

## 5. I-update at siyasatin ang diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Siyasatin ang aktuwal na diff: isinasalin muli ng default na CLI ang binagong file, kaya maaari ring baguhin ng modelo ang iba pang pananalita sa file na iyon. Hindi dapat magkaroon ng diff ang gabay na hindi binago. Hindi na dapat iulat ng pagsusuri na lipas na ang README; siyasatin ang anumang iba pang natuklasan sa halip na balewalain ang mga ito.

Nangangailangan ang pagpreserba sa antas ng block ng mga Markdown edit na ginawa ng tao ng opsyonal na translation state provider sa [Python API](api.md). Hindi ito pinapagana ng mga CLI command na ito.

## 6. Patakbuhin muli nang walang pagbabago

I-commit ang na-update na source at salin:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Kapag napapanahon ang mga salin at walang binagong configuration, nilalaktawan ng translator ang mga file. Walang dapat ipakitang diff ang huling Git command at dapat itong magtapos nang matagumpay.

## Mga susunod na hakbang

- [Isalin lamang ang README at magbukas ng pull request](github-actions.md#your-first-readme-translation-pr).
- [Pumili ng CLI, Python API, o MCP](workflows.md).
- [Mag-ulat ng problema sa pagsasalin nang hindi nagko-code](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).