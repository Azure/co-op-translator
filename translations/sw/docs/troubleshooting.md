# Utatuzi wa matatizo

Tumia ukurasa huu wakati jaribio la tafsiri linafanikiwa bila kutarajiwa, linashindwa wakati wa usanidi, au linatoa matokeo yanayohitaji kukaguliwa.

## Anza hapa

1. Kwanza endesha amri inayolenga, kama vile `translate -l "ko" -md`.
2. Ongeza `-d` kwa kumbukumbu za utatuzi zinazoonyeshwa kwenye kiweko.
3. Ongeza `-s` ili kuhifadhi kumbukumbu za utatuzi katika `<root-dir>/logs/`.
4. Endesha `co-op-review` baada ya tafsiri ili kukagua hali ya kisasa, muundo na viungo vya ndani.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Makosa ya usanidi

### Hakuna mtoa huduma wa modeli ya lugha

Hitilafu:

```text
No language model configuration found.
```

Suluhisho:

- Sanidi Azure OpenAI, OpenAI au Anthropic.
- Thibitisha kuwa vigeu vipo katika mazingira ambamo amri inaendeshwa.
- Kwa matumizi ya ndani, viweke katika `.env` kwenye mzizi wa mradi.

Tazama [Usanidi](configuration.md).

### Tahadhari ya kusitishwa kwa uchanganuzi wa picha

Onyo hili linamaanisha kuwa tafsiri ya picha inatumia Azure Vision Image Analysis 4.0. Microsoft itaisitisha tarehe 25 Septemba 2028. Simu zilizopo zinaweza kuendelea hadi wakati huo. [Chagua mbadala](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) katika mazingira yako ya ndani na mitiririko ya kazi ya CI.

### Sifa za uthibitishaji za mtoa huduma wa picha hazipo

- Kwa Document Intelligence Read, weka `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` na `AZURE_AI_SERVICE_ENDPOINT`.
- Kwa mtoa huduma chaguomsingi wa GPT-6.1 Terra, kagua sifa za Azure OpenAI na deployment. Ikiwa deployment haipo, thibitisha `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` kwenye rasilimali iliyosanidiwa.
- Ili kutafsiri maandishi pekee, tumia `-md`, `-nb` au vyote viwili.

### Ufunguo au endpoint si sahihi

Dalili zinaweza kujumuisha `401`, makosa ya ruhusa yaliyofichwa, au makosa ya ufikiaji wa endpoint.

Suluhisho:

- Hakikisha ufunguo ni wa rasilimali ileile ya Azure kama endpoint.
- Hakikisha rasilimali inasaidia mtoa huduma wa picha aliyechaguliwa unapotumia `-img`.
- Thibitisha kuwa jina la deployment ya Azure OpenAI na toleo la API vinaendana na deployment yako.
- Endesha ukiwa na kumbukumbu za utatuzi: `translate -l "ko" -md -d -s`.

## Hakuna faili zilizotafsiriwa

Sababu za kawaida:

- Bendera zilizochaguliwa haziendani na faili zako.
- Faili zilizotafsiriwa tayari zipo.
- Faili chanzo ziko katika saraka zilizotengwa.
- Amri inaendeshwa kutoka kwenye mzizi usio sahihi wa mradi.

Ukaguzi:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Tumia `--root-dir` amri inapoendeshwa nje ya mzizi wa mradi.

## Tabia isiyotarajiwa ya viungo

Uandikaji upya wa viungo hutegemea aina za maudhui zilizochaguliwa:

- `-nb` ikiwa imejumuishwa: viungo vya madaftari vinaweza kuelekeza kwenye madaftari yaliyotafsiriwa.
- `-nb` ikiwa imetengwa: viungo vya madaftari vinaweza kuendelea kuelekeza kwenye madaftari chanzo.
- `-img` ikiwa imejumuishwa: viungo vya picha vinaweza kuelekeza kwenye picha zilizotafsiriwa.
- `-img` ikiwa imetengwa: viungo vya picha vinaweza kuendelea kuelekeza kwenye picha chanzo.

Endesha tafsiri kamili ya maudhui ikiwa unataka viungo vyote vya ndani vielekee zaidi kwenye matokeo yaliyotafsiriwa:

```bash
translate -l "ko" -md -nb -img
```

Endesha ukaguzi wa viungo baada ya tafsiri:

```bash
co-op-review -l "ko"
```

## Matatizo ya uonyeshaji wa Markdown

Ikiwa Markdown iliyotafsiriwa haionyeshwi kwa usahihi:

- Hakikisha sehemu ya frontmatter inaanza na kuishia kwa `---`.
- Hakikisha idadi ya alama za code fence inalingana katika faili chanzo na zilizotafsiriwa.
- Endesha `co-op-review` ili kubaini matatizo ya kawaida ya muundo.
- Tafsiri upya faili husika ikiwa matokeo yaliharibika.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action Iliendeshwa Lakini Hakuna Ombi la Kuvuta Lililoundwa

Ikiwa `peter-evans/create-pull-request` inaripoti kuwa tawi halina commits zilizo mbele ya base, mtiririko wa kazi haukupata faili zozote za kufanya commit.

Sababu zinazowezekana:

- Uendeshaji wa tafsiri haukuleta mabadiliko.
- `.gitignore` haijumuishi `translations/`, `translated_images/`, au madaftari yaliyotafsiriwa.
- `add-paths` hailingani na saraka za matokeo zilizozalishwa.
- Hatua ya tafsiri ilisimama mapema.

Suluhisho:

1. Thibitisha kuwa faili zilizozalishwa zipo katika `translations/` au `translated_images/`.
2. Thibitisha kuwa `.gitignore` haipuuzi matokeo yaliyotengenezwa.
3. Tumia zinazolingana `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Ongeza bendera za utatuzi kwa muda kwenye amri ya translate:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Thibitisha kuwa ruhusa za mtiririko wa kazi zinajumuisha:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Ubora wa tafsiri

Tafsiri za mashine zinaweza kuhitaji kukaguliwa na binadamu. Tumia `evaluate` tu unapotaka ukadiriaji wa ubora wa majaribio na mitiririko ya kazi ya urekebishaji wa uhakika mdogo.

!!! Tahadhari "Ya majaribio"
    `evaluate` inaweza kutumia ukaguzi unaotegemea kanuni na LLM, na modeli yake ya ukadiriaji pamoja na tabia ya metadata vinaweza kubadilika. Usiijumuishe katika vizuizi vya lazima vya CI isipokuwa mtiririko wako wa kazi umeandaliwa kwa mabadiliko.

Kwa ukaguzi wa CI unaotoa matokeo yanayojirudia kwa uthabiti, tumia `co-op-review` badala yake.