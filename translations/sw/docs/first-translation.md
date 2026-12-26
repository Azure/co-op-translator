# Tafsiri, hariri na kagua mradi mdogo

Anza na faili mbili fupi za Markdown na lugha moja lengwa. Utaona mahali tafsiri zinapoandikwa, kinachotokea chanzo kinapobadilika na jinsi ya kuangalia matokeo.

## Matokeo yaliyorekodiwa

Mfano uliendeshwa tarehe 19 Septemba 2026 kwa Co-op Translator 0.21.0 na Azure OpenAI (`gpt-5-mini`). Amri za CLI ambazo hazikubadilishwa ziliendeshwa kupitia `CliRunner` ya Click, kwa kutumia wheel iliyoundwa na vitegemezi vya Python vilivyokuwepo.

| Hatua | Matokeo |
| --- | --- |
| Onyesho la kuchungulia | Imetoka na msimbo 0; hakuna tafsiri ya modeli iliyoombwa |
| Tafsiri ya awali | Imetoka na msimbo 0; sekunde 27.36 |
| Ukaguzi wa awali | Imetoka na msimbo 0 |
| Hariri README na ukague | Imetoka na msimbo 1; tafsiri iliyopitwa na wakati imegunduliwa |
| Sasisha tafsiri | Imetoka na msimbo 0; sekunde 22.17 |
| Ukaguzi baada ya kusasisha | Imetoka na msimbo 0; hakuna hitilafu wala maonyo |
| Mwongozo ambao haukubadilishwa | Baiti zilezile kabla na baada ya kusasisha README |
| Endesha tena | Imetoka na msimbo 0; heshi zinafanana kwa faili zote za tafsiri |

Haya ni vipimo vya uendeshaji mmoja mmoja, si hakikisho la utendaji. Muda wa usanidi haujajumuishwa; gharama za mtoa huduma hazikupimwa. Hata uendeshaji usiobadilika unaweza kufanya ukaguzi wa hali ya mtoa huduma.

Kagua [tafsiri ya awali](../../../docs/assets/demo/before.txt), [tafsiri iliyosasishwa](../../../docs/assets/demo/after.txt), [tofauti kamili ya tafsiri](../../../docs/assets/demo/update.diff), [ukaguzi wa iliyopitwa na wakati](../../../docs/assets/demo/review-stale.txt), [ukaguzi wa mwisho](../../../docs/assets/demo/review-after.txt), pamoja na [maelezo ya uendeshaji](../../../docs/assets/demo/results.json). Tafsiri ya faili nzima inaweza kubadilisha maneno mengine, kama tofauti iliyonaswa inavyoonyesha. Vielelezo vyote viwili vya maandishi vinahifadhi kanusho lililozalishwa.

Ukaguzi wa binadamu bado ni muhimu: sasisho lililonaswa linatumia `[사용 가이드](guide.md)을`; kiambishi cha Kikorea kinachofaa kinapaswa kuwa `[사용 가이드](guide.md)를`. Vielelezo vya maandishi huhifadhi matokeo haya jinsi yalivyo badala ya kuwasilisha tafsiri iliyohaririwa kana kwamba ni matokeo ya modeli. Ukaguzi wa muundo unafaulu licha ya tatizo hili la maneno.

## 1. Andaa folda ndogo

Tumia Python 3.11–3.14 na [usanidi wa mazingira pepe](configuration.md#local-runtime-setup). Toleo lililofungwa hapa linazalisha upya mfano uliorekodiwa wa 0.21.0; si toleo linalopendekezwa kwa mradi mpya. Kwa usanidi mpya, fuata mwongozo wa usanidi. [Mtiririko wa kazi wa mawakala](agents.md) unahitaji toleo la 0.22.0 au jipya zaidi.

Ili kuzalisha upya mfano huu, sakinisha toleo lake lililorekodiwa:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Pakua [README.txt](../../../docs/assets/demo/README.txt) na [guide.txt](../../../docs/assets/demo/guide.txt) kwenye folda hii, na uzihifadhi kama `README.md` na `guide.md`. Hizi ni hati za kubuni za mradi mdogo; hakuna haja ya kusakinisha programu yoyote.

README ina kizuizi cha msimbo na kiungo cha `guide.md`. Sentensi yake ya mwisho ni:

```text
Notes are saved locally.
```

Weka hati hizi mbili pekee za chanzo kwenye folda hii. Amri zote zinazofuata zinatekelezwa ndani ya `translation-demo` na hufanya kazi katika Bash na PowerShell.

## 2. Hakiki bila vitambulisho vya kuingia

```bash
translate -l "ko" -md --dry-run
```

Onyesho la kuchungulia hukadiria kazi ya tafsiri bila kuita modeli wala kuandika tafsiri. Makadirio ya tokeni si nukuu ya gharama. Uendeshaji wa kwanza unapaswa kutambua faili zote mbili za Markdown kama kazi mpya.

## 3. Chagua mtoa huduma na utafsiri

Sanidi mtoa huduma mmoja ukitumia [mwongozo wa usanidi](configuration.md): Azure OpenAI, OpenAI au Anthropic. Tafsiri ya maandishi kwa OpenAI na Anthropic haihitaji akaunti ya Azure. Huduma za picha hazihitajiki kwa mfano huu.

Ukitumia faili ya ndani ya `.env` , ongeza `.env` kwenye folda hii `.gitignore`. Simu za tafsiri hutumia akaunti yako ya mtoa huduma na zinaweza kusababisha gharama.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Fungua `translations/ko/README.md` na `translations/ko/guide.md`. Kagua maneno ya Kikorea, kizuizi cha msimbo na kiungo kutoka README iliyotafsiriwa kwenda kwenye mwongozo uliotafsiriwa. Maneno yatakayotolewa hutofautiana kulingana na modeli.

`co-op-review` hukagua uhalisia wa sasa, muundo na viungo vya ndani. Matokeo ya kufaulu hayathibitishi usahihi wa lugha. Tatua hitilafu zozote zilizoripotiwa kabla ya kuendelea.

Rekodi hali msingi iliyofaulu kwa Git (sanidi kwanza utambulisho wako wa Git ikihitajika):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Badilisha chanzo

Katika `README.md`, badilisha `Notes are saved locally.` na:

```text
Notes are saved locally as Markdown files.
```

Acha `guide.md` bila kubadilika. Kisha endesha:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Ukaguzi unapaswa kuripoti kwamba tafsiri ya README imepitwa na wakati na umalize bila kufaulu. Hii ndiyo hali ya muda inayotarajiwa. Onyesho la kuchungulia linapaswa kutambua kazi ya README iliyobadilishwa.

## 5. Sasisha na kagua tofauti

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Kagua tofauti halisi: CLI chaguomsingi hutafsiri upya faili iliyobadilishwa, kwa hivyo modeli inaweza pia kusahihisha maneno mengine katika faili hiyo. Mwongozo ambao haukubadilishwa haupaswi kuwa na tofauti. Ukaguzi haupaswi tena kuripoti kwamba README imepitwa na wakati; chunguza matokeo mengine yoyote badala ya kuyapuuza.

Kuhifadhi mabadiliko ya Markdown yaliyofanywa na binadamu katika kiwango cha vizuizi kunahitaji mtoa huduma wa hiari wa hali ya tafsiri katika [API ya Python](api.md). Haijawezeshwa na amri hizi za CLI.

## 6. Endesha tena bila mabadiliko

Weka chanzo na tafsiri iliyosasishwa kwenye commit:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Tafsiri zikiwa za sasa na usanidi ukiwa haujabadilika, kitafsiri huruka faili hizo. Amri ya mwisho ya Git haipaswi kutoa tofauti yoyote na inapaswa kumaliza kwa mafanikio.

## Hatua zinazofuata

- [Tafsiri README pekee kisha fungua ombi la kuunganisha](github-actions.md#your-first-readme-translation-pr).
- [Chagua CLI, API ya Python au MCP](workflows.md).
- [Ripoti tatizo la tafsiri bila kuandika msimbo](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).