# Tumia Co-op Translator pamoja na wakala wa AI

Tafsiri nyaraka za hazina, kisha uzisasisha kadiri chanzo kinavyobadilika.
Skill ya Co-op Translator humpa wakala hatua za kukagua wigo, kuhakiki
kazi, kutafsiri, na kuangalia matokeo.

## Wakati wa kuitumia

| Ombi | Utumie Co-op Translator? |
| --- | --- |
| Tafsiri masomo ya Markdown yaliyounganishwa katika lugha kadhaa | Ndiyo: hifadhi mpangilio wa hazina na kagua matokeo. |
| Sasisha tafsiri zilizopo baada ya muunganisho | Ndiyo: tambua faili zinazokosekana au zilizopitwa na wakati na uruke tafsiri ambazo hazijabadilika. |
| Tafsiri daftari huku ukihifadhi seli za msimbo na matokeo | Ndiyo: tumia API ya maudhui inayosaidiwa na wakala au mtoa huduma aliyesanidiwa. |
| Kagua upya wa tafsiri bila kuita modeli | Ndiyo: endesha ukaguzi unaoweza kurudiwa. |
| Tafsiri sentensi moja fupi kwenye gumzo | Kwa kawaida hakuna zana inayohitajika. |
| Tafsiri mifuatano ya UI ya programu katika vifurushi vya rasilimali | Tumia mtiririko wa kazi unaofaa umbizo hilo la rasilimali. |

Hakuna kiwango cha kudumu cha ukubwa wa hati. Dalili muhimu ni faili nyingi
au lugha nyingi, viungo na msimbo vinavyopaswa kuhifadhiwa wakati wa kutafsiri, na masasisho
ya mara kwa mara. Hata hazina ndogo inaweza kufaidika na usawazishaji.

## Sakinisha skill

Kifurushi kiko kwenye
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Kina manifesti ya programu-jalizi inayoweza kubebeka na skill moja. Kinahitaji wakala mwenye
ufikiaji wa faili za ndani na amri. Hakijumuishi Python, vitambulisho vya ufikiaji wa modeli, wala
seva ya MCP.

### Programu-jalizi ya Codex

Kutoka kwenye checkout iliyo na programu-jalizi, sajili soko lake na usakinishe:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Kifurushi kinapopatikana kwenye tawi chaguomsingi la upstream, usakinishaji wa mbali
unaweza kutumia:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Njia teule za checkout hupunguza checkout kwenye faili za soko na programu-jalizi. Ongeza
`--ref <branch-or-tag>` wakati wa kujaribu kifurushi kabla hakijafika kwenye toleo la chaguomsingi la
tawi.

Fungua kipindi kipya cha wakala baada ya usakinishaji. Katika programu ya kompyuta ya mezani inayotumika,
soko la hazina pia huonyesha programu-jalizi kwenye kivinjari cha programu-jalizi.
Ikiwa mabadiliko hayaonekani, pakia upya programu kama ilivyoelezwa kwenye nyaraka zake za programu-jalizi.

### Wateja wengine wanaotumia Agent Skills

Nakili `plugins/co-op-translator/skills/co-op-translator` saraka nzima
kwenye eneo la skill linaloungwa mkono na mteja wako. Hifadhi `references/` pamoja na
`SKILL.md`. Fuata maelekezo ya usakinishaji ya mteja; kuweka skill mahali fulani kwenye hazina hakuhakikishi kwamba mteja ataipakia.
mahali fulani kwenye hazina hakuhakikishi kwamba mteja ataipakia.

Kwa wateja wanaotumia MCP, iliyopo [seva ya MCP](mcp.md) hutoa API zilezile za
tafsiri. Isanidi kivyake ukitaka miito ya zana badala ya
amri za Python za ndani.

## Mwombe wakala atafsiri

Kwa matumizi ya kwanza yaliyo wazi na programu-jalizi ya Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex hutambua skills za programu-jalizi kama `plugin-name:skill-name`. Ikiwa ulinakili
skill ya kujitegemea badala yake, jina lake ni `co-op-translator`. Tumia jina linaloonyeshwa na
kiteuzi cha skills cha mteja wako.

Kisha jaribu ombi bila jina la bidhaa:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Skill huruhusu kuitwa kwa njia isiyo wazi. Ikiwa itachaguliwa hutegemea
mazingira mwenyeji, ombi, na skills nyingine zinazopatikana. Usakinishaji hufanya skill
ipatikane; hauhakikishi kuchaguliwa kwa kila ombi la tafsiri.

## Chagua anayepiga miito ya modeli

| Hali | Kinachotokea | Vitambulisho vya ufikiaji |
| --- | --- | --- |
| Kundi la hazina | Co-op Translator hutambua faili, huita mtoa huduma, huandika tafsiri na metadata ya upya. | [Azure OpenAI, OpenAI, au Anthropic](configuration.md) |
| Maudhui yanayosaidiwa na wakala | Wakala mwenyeji hutafsiri vipande vilivyoandaliwa vya Markdown au daftari; Co-op Translator huunda upya maudhui. | Hakuna ufunguo tofauti wa LLM wa Co-op Translator |
| Ukaguzi au jaribio lisilotekeleza | Co-op Translator hukagua faili za ndani au kukadiria kazi. | Hakuna vitambulisho vya ufikiaji wa mtoa huduma |

Usajili wa wakala hautoi vitambulisho vya ufikiaji wa mtoa huduma kwa makundi ya
hazina. Maudhui yanayosaidiwa na wakala hayaundi metadata ya usawazishaji wa hazina.
Tafsiri inayosaidiwa na wakala bado hutumia matumizi ya modeli ya wakala mwenyeji.
Makundi ya hazina hutumia malipo na kiwango cha matumizi cha mtoa huduma aliyesanidiwa. Ukaguzi na
majaribio yasiyotekeleza hayapigi miito ya modeli ya tafsiri, ingawa kumwomba wakala ayatekeleze
bado hutumia mgao wa wakala huyo.
Tafsiri ya maandishi kwenye picha hutumia [mtoa huduma wa picha aliyesanidiwa](configuration.md#azure-ai-vision). Tazama [API](api.md) na [mifano ya MCP](mcp.md) kwa maelezo kamili ya miingiliano.

Usawazishaji wa kawaida hutafsiri tena faili zilizopitwa na wakati na unaweza kubatilisha
maneno ya binadamu yaliyokubaliwa. Kagua tofauti. Miunganisho inayohifadhi mabadiliko yaliyokubaliwa inaweza
kutumia hiari [mtoa huduma wa hali ya tafsiri](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Fanya mtiririko wa kazi uonekane kwenye hazina inayoutumia

Ikiwa hazina yako tayari inatumia Co-op Translator, ongeza agizo fupi kwenye
mwongozo wa wakala ambao mteja wako huisoma. Kwa mfano:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Hiki ni kidokezo cha kuelekeza kwa hazina hiyo. Hakisakinishi kifurushi wala
kusajili skill duniani kote.

## Ugunduzi kabla ya usakinishaji

Hizi ni hatua tofauti:

1. **Tafuta mradi.** Nyaraka zinazoweza kutafutwa, metadata ya kifurushi, viungo kutoka
   kwenye hazina zinazotumia, na orodha iliyochapishwa ya saraka huwapa mawakala njia
   za kuupata Co-op Translator.
2. **Sakinisha au washa muunganisho.** Mtumiaji au wakala hupakia skill kupitia
   njia ya usakinishaji inayotumika.
3. **Ichague kwa kazi.** Mwenyeji huona maelezo yake na anaweza kuichagua kwa
   ombi linalolingana.

Mabadiliko ya README pekee hayawezi kufanya kila wakala agundue na kusakinisha zana. Soko la
hazina ni njia ya usambazaji, si orodha ya saraka ya umma.
Kuchapisha kwenye saraka ya umma kunahitaji uwasilishaji na ukaguzi tofauti. Tazama
[matengenezo ya programu-jalizi](agent-plugin-maintenance.md) kwa upakiaji wa kifurushi na uthibitishaji.