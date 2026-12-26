# Darbo eigos komandos

Vykdykite komandas naudodami projekto Python aplinką ir iš šaltinio šakninio katalogo,
nebent aiškiai nurodytas šakninis katalogas. Pavyzdyje nurodytas kalbas pakeiskite
naudotojo pasirinktomis kalbomis.

## Saugyklos vertimas ir sinchronizavimas

Markdown failams ir bloknotams naudokite numatytąjį `translations/<lang>/` išdėstymą:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Naudokite tik `-md` kai bloknotai nepatenka į apimtį. Jei nenurodyta turinio tipo vėliavėlė,
vertimas apima vaizdus ir reikalauja Vision konfigūracijos.
Peržiūros CLI kartu tikrina Markdown failus ir bloknotus; naudokite `run_review` su
aiškiai nurodytais tipais, kai reikia siauresnės peržiūros. Aptikusi klaidų, peržiūra grąžina nenulinį išėjimo
kodą arba per Python iškviečia `RuntimeError` Klaidų. Prieš laikydami tai vykdymo nesėkme, išnagrinėkite
nurodytas problemas.

Antroji komanda iškviečia teikėją ir įrašo failus. Įprastas orkestravimas
taip pat gali atnaujinti README kalbų lenteles, perkelti senas kalbų aplankų struktūras ir
išvalyti našlaičių vertimus. Peržiūrėkite galutinį skirtumą. `-y` pašalina interaktyvius
raginimus; tai neišplečia naudotojo suteikto leidimo.

Struktūrizuota eigos informacija pateikiama naudojant `co-op.translation.event.v1`. Skaitykite `type`, `stage_key`,
`language`, `current_path`, `completed`ir `total` jei yra. Skaičiai taikomi konkretiems
etapams. Išnagrinėkite klaidas ir galutinės peržiūros rezultatus, o ne vien paskutinį įvykį.
`--dry-run` neįrašo įvykių failo.

Jei naudojate tinkintus išdėstymus, pasitelkite viešąją API. Ji veikia nepriklausomai nuo naujesnių
CLI išvesties katalogo vėliavėlių:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Atidžiai peržiūrėkite tinkintus išdėstymus: jei diagnostika sugeneruotus vertimus laiko
šaltinio failais, prieš interpretuodami skaičių patikrinkite failų aptikimą ir išimtis.
Nešalinkite vertimų ir nenuslopinkite visos įspėjimų klasės vien tam, kad peržiūra būtų sėkminga.

Jei jau naudojate MCP, iškvieskite `run_translation` su tais pačiais nustatymais ir
`dry_run=true`. Norėdami vykdyti jau autorizuotą darbą, nustatykite `dry_run=false` ir
`confirm_write=true`. Patikrinkite `ok`, `error`ir `events`. Vėliau naudokite `run_review`
. Įrankių pavadinimų vardų sritis gali priklausyti nuo pagrindinės sistemos.

## Markdown su agento pagalba

Viešoji Python API ir MCP naudoja tą pačią paruošimo/ir užbaigimo sutartį. Naudodami Python,
įrašykite užduotį ir išverstus fragmentus UTF-8 koduotu JSON formatu už šaltinio failų paieškos ribų, jei
skirtingoms komandoms reikia bendrinti būseną. Nelaikykite užduoties būsenos tik atmintyje
tarp apvalkalo procesų.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` ir `completed_translations` aukščiau yra šaltinis ir tikrieji vertimai, kuriuos pateikė pagrindinis agentas. Tai nėra automatinis teikėjo
iškvietimų ciklas. Jei paskirties vietoje keičiasi santykiniai keliai, prieš įrašydami iškvieskite
ir patikrinkite perrašytus kodo pavyzdžius: `rewrite_markdown_paths`
prieš įrašydami ir patikrinkite perrašytus kodo pavyzdžius:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Naudodami MCP, pateikite visą originalų `job` ir išverstus fragmentus įrankiui
`finish_markdown_agent_translation`, tada įrašykite grąžintą `content`.

## Bloknotai su agento pagalba

Vietoj to naudokite `start_notebook_agent_translation(notebook, language_code, source_path)` ir
`finish_notebook_agent_translation(job, translated_chunks)` . Išverskite
grąžintus Markdown langelių fragmentus. Išsaugokite langelių ID, kodą, išvestis, vykdymų
skaičių ir bloknoto metaduomenis. Pakeistiems keliams naudokite `rewrite_notebook_paths` pakeistiems keliams.
Užbaigimo rezultatas JSON eilutę įrašo į `result["notebook"]`; Markdown
naudoja `result["content"]`. Patikrinkite `result["warnings"]`, išanalizuokite bloknoto
JSON ir palyginkite ne Markdown langelius su šaltiniu.

## Konfigūracija ir dabartinė nuorodinė medžiaga

Naudokite esamą konfigūraciją. Saugyklos paketiniams veiksmams reikia Azure OpenAI, OpenAI arba
Anthropic prisijungimo duomenų; tekstui vaizduose papildomai reikia Azure AI Vision. Pirmiau aprašytam pagrindinio
agento režimui šių teikėjų prisijungimo duomenų nereikia.

- [Teikėjų konfigūracija](https://azure.github.io/co-op-translator/configuration/)
- [Python API](https://azure.github.io/co-op-translator/api/)
- [MCP sąranka ir įrankiai](https://azure.github.io/co-op-translator/mcp/)
- [CLI nuoroda](https://azure.github.io/co-op-translator/cli/)

Jei veikimas skiriasi, žr. įdiegtos versijos žinyną ir šias nuorodas.