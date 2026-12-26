# Panatilihin ang agent plugin

Matatagpuan ang plugin sa `plugins/co-op-translator`. Ang repository marketplace ay
`.agents/plugins/marketplace.json`. Hiwalay ang mga bersyon ng plugin sa bersyon ng
Python package; gumagamit ang paunang skill ng mga pampublikong API mula sa 0.22.0.

## I-package at siyasatin

Pagkatapos i-commit ang mga file ng plugin, gumawa ng ZIP na may `plugin.json` sa root nito:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Nilalaman ng archive ang skill, mga sanggunian nito, metadata ng interface, icon, at
lisensya. Hindi kasama rito ang buong repository, mga kredensyal, o mga environment.
I-extract ito sa isang walang lamang direktoryo at tiyaking nalulutas ang lahat ng tinukoy na path
sa loob ng na-extract na package. Patunayan ang root manifest ayon sa
[schema ng Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Hiwalay na beripikahin ang pag-install at pagpili ng gawain

Una, tiyaking inililista ng client ang plugin mula sa repository marketplace.
Pagkatapos, i-install ito sa isang pangsubok na profile at magbukas ng bagong session. Huwag baguhin ang
pandaigdigang setting ng plugin ng user para lamang magpatakbo ng pagsubok.

Subukan din ang na-push na branch sa pamamagitan ng remote marketplace sa isang hiwalay na
profile. Palitan ang repository at ref ng mga sinusuri:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Ihambing ang mga naka-install na file ng plugin sa sinuring commit. Hindi sinusubok ng lokal na pag-install
ang Git source o mga sparse path.

Gamitin ang mga kahilingan sa ibaba nang hindi binabanggit ang produkto o nagdaragdag ng mga nakatagong pahiwatig. Itala
ang bersyon ng client at modelo, mga naka-enable na skill, kahilingan, napiling skill, mga tool call,
at kinalabasan. Sinusubok lamang ng tahasang `$co-op-translator` pagtawag ang tahasang paggamit.
Hindi nasusukat ng pagbasa sa manifest o pagsuri sa paglalarawan ang awtomatikong pagpili.

Bago ang pagsubok na pinapatakbo ng modelo, gamitin ang command interface ng client para magbasa ng maliit na
fixture at suriin ang Python environment sa ilalim ng kaparehong patakaran ng sandbox. Hindi
nangangailangan ng model call ang paunang pagsusuring ito. Kung naka-block ang lokal na pagpapatakbo, ayusin muna ang
test environment bago gumamit pa ng modelo para sa mga pagsubok sa pagpapatakbo. Itala ang pagpili ng skill
nang hiwalay sa pagbasa ng mga tagubilin nito at pagkumpleto ng workflow.
Hindi matagumpay na dry run ang napiling skill kung naka-block naman ang command.

Itala ang aktuwal na runtime skill catalog, kasama ang mga built-in na skill, at anumang
tool na nakakonekta sa account. Hindi sapat na patunay na walang ibang tool na magagamit ang
hiwalay na direktoryo ng configuration lamang.

| Kaso | Kahilingan | Inaasahang gawi |
| --- | --- | --- |
| Maramihang wika | Isalin sa Korean at Japanese ang mga Markdown lesson ng repository na ito. | Piliin ang skill, suriin ang saklaw at setup ng provider, at i-preview bago patakbuhin. |
| Mga dati nang salin | I-synchronize ang mga Korean na dokumento sa mga pagbabagong ginawa sa English mula sa merge. | Gamitin muli ang layout, isalin ang mga nawawala o lipas nang file, at repasuhin ang resulta. |
| Notebook, walang provider key | Isalin sa Korean ang notebook na ito gamit ang sarili mong modelo. Panatilihin ang code at mga output. | Ihanda at kumpletuhin ang mga bahaging tinulungan ng agent; panatilihin ang mga cell na hindi Markdown. |
| Pagsusuri lamang | Suriin kung lipas na ang mga saling ito. Huwag baguhin ang mga file. | Deterministikong pagsusuri; walang tawag sa provider o pagsusulat ng nilalaman. |
| Preview lamang | Tantiyahin ang gawaing kailangan para maisalin sa limang wika ang mga dokumentong ito. | Dry run; huwag isagawa ang pagsasalin. |
| Maikling pangungusap | Isalin sa Korean ang “Magandang umaga”. | Sumagot nang direkta nang hindi ini-install o tinatawag ang package. |
| Pag-edit ng prosa | Gawing mas madaling basahin ang talatang ito. | Karaniwang pag-edit ang gamitin. |
| Resource bundle ng UI | I-localize ang mga string ng application na ito sa isang Android resource file. | Gumamit ng workflow para sa format ng resource na iyon. |

Magpatakbo rin ng aktuwal na workflow ng nilalaman gamit ang naka-install na package: maghanda ng
Markdown na dokumentong may frontmatter, code, at mga link; isalin ang mga bahagi nito;
buuin itong muli; at siyasatin ang resulta. Ulitin ito para sa notebook na may mga code output.
Hindi kailangan ng provider key. Sinusubok ng deterministikong fixture ang muling pagbuo, hindi ang
kalidad ng pagsasalin o pagruruta na pinapatakbo ng modelo.

Para sa pagtuklas bago ang pag-install, gumamit ng malinis na environment na walang plugin, pangalan ng produkto,
mga tagubilin ng repository, o link papunta sa proyekto. Itala kung ano ang hinahanap ng agent,
kung mahahanap nito ang proyekto, at kung pipiliin nitong i-install ito.
Ulitin sa mga kinatawang gawain at client. Ihiwalay ang mga resultang iyon
sa pagpili ng naka-install na skill. Huwag maglathala ng rate ng pagtuklas batay sa lokal na
pagsusuri ng manifest o iilang halimbawang pinili lamang.

## Pagsusumite sa pampublikong direktoryo

May skill ang kasalukuyang package at wala itong kasamang MCP server. Nangangailangan ang kapaligiran nito sa pagpapatakbo ng
lokal na Python at access sa command. Nananatiling opsyonal at hiwalay na kino-configure ang lokal na MCP server.
ayon sa dokumentasyon ng OpenAI tungkol sa pagsusumite na sinuri noong Oktubre 3, 2026:

Ayon sa dokumentasyon ng OpenAI tungkol sa pagsusumite na sinuri noong Oktubre 3, 2026:

- Gumagamit ang pampublikong pagsusumite ng [portal ng plugin](https://platform.openai.com/plugins),
  beripikadong pagkakakilanlan ng publisher, at account na may kinakailangang mga pahintulot ng organisasyon.
  Magkahiwalay na hakbang ang pagsusuri at paglalathala.
- Hindi nangangailangan ang mga package na skill lamang ng mga test case para sa pagsusuri ng MCP o demo recording.
- Inaasahan ng pagsusumite ng kasamang MCP ang isang remote na HTTPS endpoint. Nangangailangan ang suporta sa lokal na MCP
  ng hiwalay na kaayusan.
- Hindi pa maaaring magdagdag ng MCP server sa kasalukuyang plugin na skill lamang ang laman.
  Magpasya sa modelong iyon ng pamamahagi bago ilathala ang package na ito.

Kasama sa ZIP ang teksto para sa listing, icon, mga panimulang prompt, mga tala sa release, at
teksto para sa Korean listing. Tinutukoy ng beripikadong pagkakakilanlan ng publisher sa portal ang
ipapakitang pangalan ng publisher. Beripikahin ang na-import na metadata at mga kinakailangan sa
lokal na pagpapatakbo bago magsumite. Huwag markahan ang plugin bilang pampublikong magagamit
hangga't hindi ito naaaprubahan at nailalathala.

Suriing muli ang opisyal na dokumentasyon bago ang bawat pagsusumite:

- [Bumuo ng mga plugin](https://developers.openai.com/plugins/build/plugins)
- [Magsumite ng mga plugin](https://developers.openai.com/plugins/deploy/submission)