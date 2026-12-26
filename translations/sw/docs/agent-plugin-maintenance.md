# Dumisha programu-jalizi ya agent

Programu-jalizi iko katika `plugins/co-op-translator`. Soko la hazina ni
`.agents/plugins/marketplace.json`. Matoleo ya programu-jalizi ni tofauti na
toleo la kifurushi cha Python; ujuzi wa awali hutumia API za umma kutoka 0.22.0.

## Pakia na ukague kifurushi

Baada ya kufanya commit ya faili za programu-jalizi, tengeneza ZIP yenye `plugin.json` kwenye mzizi wake:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Kumbukumbu ina ujuzi, marejeleo yake, metadata ya kiolesura, ikoni na
leseni. Haijumuishi hazina nzima, vitambulisho vya kuingia au mazingira.
Itoe kwenye saraka tupu na uhakikishe kwamba njia zote zilizorejelewa zinapatikana
ndani ya kifurushi kilichotolewa. Thibitisha manifesti ya mzizi kwa kutumia
[Schema ya Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Thibitisha usakinishaji na uteuzi wa kazi kila kimoja kivyake

Kwanza hakikisha kwamba kiteja kinaorodhesha programu-jalizi kutoka kwenye soko la hazina.
Kisha isakinishe katika wasifu wa majaribio na ufungue kipindi kipya. Usibadilishe
mipangilio ya jumla ya programu-jalizi ya mtumiaji ili tu kufanya jaribio.

Pia jaribu tawi lililopushwa kupitia njia ya soko la mbali katika wasifu tofauti.
Badilisha hazina na ref kwa zile zinazokaguliwa:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Linganisha faili za programu-jalizi iliyosakinishwa na commit iliyokaguliwa. Usakinishaji wa ndani
haujaribu chanzo cha Git wala njia teule.

Tumia maombi yaliyo hapa chini bila kutaja bidhaa au kuongeza vidokezo vilivyofichwa. Rekodi
toleo la kiteja na modeli, ujuzi uliowezeshwa, ombi, ujuzi uliochaguliwa, miito ya zana,
na matokeo. Kuitaja `$co-op-translator` wazi pekee hujaribu matumizi ya wazi.
Kusoma manifesti au kukagua maelezo hakupimi uteuzi wa kiotomatiki.

Kabla ya jaribio linaloendeshwa na modeli, tumia kiolesura cha amri cha kiteja kusoma faili ndogo ya
majaribio na kuangalia mazingira ya Python chini ya sera hiyo hiyo ya sandbox. Ukaguzi huu wa
awali hauhitaji mwito wa modeli. Ikiwa utekelezaji wa ndani umezuiwa, rekebisha mazingira ya
majaribio kabla ya kutumia zaidi modeli katika majaribio ya utekelezaji. Rekodi uteuzi wa ujuzi
kando na kusoma maagizo yake na kukamilisha mtiririko wake wa kazi.
Ujuzi uliochaguliwa lakini amri yake imezuiwa si jaribio kavu lililofaulu.

Rekodi katalogi halisi ya ujuzi wa wakati wa utekelezaji, ikijumuisha ujuzi uliojengewa ndani, pamoja na
zana zilizounganishwa na akaunti. Saraka ya usanidi iliyotengwa pekee haithibitishi
kwamba hakuna zana nyingine zinazopatikana.

| Kisa | Ombi | Tabia inayotarajiwa |
| --- | --- | --- |
| Lugha nyingi | Tafsiri masomo ya Markdown ya hazina hii kwa Kikorea na Kijapani. | Chagua ujuzi, kagua upeo na usanidi wa mtoa huduma, kisha hakiki kabla ya kuendesha. |
| Tafsiri zilizopo | Sawazisha nyaraka za Kikorea na mabadiliko ya Kiingereza yaliyotokana na muunganisho. | Tumia tena mpangilio, tafsiri faili zinazokosekana au zilizopitwa na wakati, kisha kagua matokeo. |
| Daftari, bila ufunguo wa mtoa huduma | Tafsiri daftari hili kwa Kikorea ukitumia modeli yako mwenyewe. Hifadhi msimbo na matokeo yake. | Andaa na ukamilishe vipande vinavyosaidiwa na agent; hifadhi seli zisizo za Markdown. |
| Ukaguzi pekee | Angalia kama tafsiri hizi zimepitwa na wakati. Usibadilishe faili. | Ukaguzi bainifu; hakuna miito ya mtoa huduma wala uandishi wa maudhui. |
| Hakiki pekee | Kadiria kazi ya kutafsiri nyaraka hizi kwa lugha tano. | Jaribio kavu; hakuna utekelezaji wa tafsiri. |
| Sentensi fupi | Tafsiri “Good morning” kwa Kikorea. | Jibu moja kwa moja bila kusakinisha au kuitumia kifurushi. |
| Uhariri wa maandishi | Fanya aya hii iwe rahisi kusoma. | Tumia uhariri wa kawaida. |
| Kifurushi cha rasilimali za kiolesura | Tafsiri mifuatano hii ya programu katika faili ya rasilimali za Android. | Tumia mtiririko wa kazi unaofaa muundo huo wa rasilimali. |

Pia endesha mtiririko mmoja halisi wa kazi ya maudhui ukitumia kifurushi kilichosakinishwa: andaa
hati ya Markdown yenye frontmatter, msimbo na viungo; tafsiri vipande vyake;
ijenge upya na ukague matokeo. Rudia kwa daftari lenye matokeo ya msimbo.
Hakuna ufunguo wa mtoa huduma unaohitajika. Faili bainifu ya majaribio hukagua ujenzi upya, si
ubora wa tafsiri wala uelekezaji unaoendeshwa na modeli.

Kwa ugunduzi kabla ya usakinishaji, tumia mazingira safi yasiyo na programu-jalizi, jina la bidhaa,
maagizo ya hazina au kiungo cha mradi. Rekodi kile ambacho agent
hutafuta, kama anaupata mradi na kama anaamua kuusakinisha.
Rudia kwa kazi na viteja wakilishi. Weka matokeo hayo kando
na uteuzi wa ujuzi uliosakinishwa. Usichapishe kiwango cha ugunduzi kinachotegemea ukaguzi wa
manifesti za ndani au mifano michache iliyochaguliwa kwa makusudi.

## Uwasilishaji kwenye saraka ya umma

Kifurushi cha sasa kina ujuzi na hakina seva ya MCP iliyojumuishwa. Mazingira yake ya utekelezaji
yanahitaji Python ya ndani na ufikiaji wa amri. Seva ya MCP ya ndani inabaki kuwa
muunganisho wa hiari unaosanidiwa kando.

Kulingana na nyaraka za uwasilishaji za OpenAI zilizokaguliwa tarehe 3 Oktoba 2026:

- Uwasilishaji wa umma hutumia [lango la programu-jalizi](https://platform.openai.com/plugins),
  utambulisho wa mchapishaji uliothibitishwa, na akaunti yenye ruhusa zinazohitajika za shirika.
  Ukaguzi na uchapishaji ni hatua tofauti.
- Vifurushi vyenye ujuzi pekee havihitaji visa vya majaribio vya ukaguzi wa MCP wala rekodi ya onyesho.
- Uwasilishaji wa MCP iliyojumuishwa unahitaji kituo cha mbali cha HTTPS. Usaidizi wa MCP ya ndani
  unahitaji mpangilio tofauti.
- Kwa sasa, seva ya MCP haiwezi kuongezwa kwenye programu-jalizi iliyopo yenye ujuzi pekee.
  Amua kuhusu modeli hiyo ya usambazaji kabla ya kuchapisha kifurushi hiki.

ZIP ina maandishi ya tangazo, ikoni, vidokezo vya kuanzia, maelezo ya toleo na
maandishi ya tangazo kwa Kikorea. Utambulisho wa mchapishaji uliothibitishwa kwenye lango huamua
jina la mchapishaji linaloonyeshwa. Thibitisha metadata iliyoletwa na mahitaji ya
utekelezaji wa ndani kabla ya kuwasilisha. Usitie alama kwamba programu-jalizi inapatikana kwa umma
mpaka iwe imeidhinishwa na kuchapishwa.

Kagua tena nyaraka rasmi kabla ya kila uwasilishaji:

- [Tengeneza programu-jalizi](https://developers.openai.com/plugins/build/plugins)
- [Wasilisha programu-jalizi](https://developers.openai.com/plugins/deploy/submission)