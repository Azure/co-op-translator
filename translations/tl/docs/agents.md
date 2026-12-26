# Gamitin ang Co-op Translator kasama ng isang AI agent

Isalin ang dokumentasyon ng repository, pagkatapos ay panatilihin itong napapanahon habang nagbabago ang source.
Ibinibigay ng skill ng Co-op Translator sa isang agent ang mga hakbang para siyasatin ang saklaw, silipin muna
ang gawain, isalin ito, at suriin ang resulta.

## Kailan ito gagamitin

| Kahilingan | Gamitin ba ang Co-op Translator? |
| --- | --- |
| Isalin sa ilang wika ang mga naka-link na Markdown lesson | Oo: panatilihin ang ayos ng repository at suriin ang output. |
| I-update ang mga kasalukuyang salin pagkatapos ng merge | Oo: tukuyin ang mga nawawala o luma nang file at laktawan ang mga saling hindi nagbago. |
| Magsalin ng notebook habang pinananatili ang mga code cell at output | Oo: gamitin ang content API na tinutulungan ng agent o isang naka-configure na provider. |
| Suriin kung napapanahon ang salin nang hindi tumatawag sa model | Oo: magsagawa ng deterministikong pagsusuri. |
| Magsalin ng isang maikling pangungusap sa chat | Karaniwang hindi na kailangan ng tool. |
| I-localize ang mga UI string ng application sa mga resource bundle | Gumamit ng workflow para sa format ng resource na iyon. |

Walang nakapirming limitasyon sa laki ng dokumento. Kabilang sa mga kapaki-pakinabang na palatandaan ang maraming
file o wika, mga link at code na dapat manatiling buo pagkatapos isalin, at paulit-ulit na
mga update. Maaari pa ring makinabang sa synchronization ang isang maliit na repository.

## I-install ang skill

Nasa package ang
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Naglalaman ito ng portable na plugin manifest at isang skill. Nangangailangan ito ng agent na may
lokal na access sa file at command. Hindi kasama rito ang Python, mga credential ng model, o
isang MCP server.

### Codex plugin

Mula sa checkout na naglalaman ng plugin, irehistro ang marketplace nito at i-install ito:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Kapag nasa upstream default branch na ang package, maaari mong gamitin ang remote install
na ito:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Nililimitahan ng mga sparse path ang checkout sa mga file ng marketplace at plugin. Idagdag ang
`--ref <branch-or-tag>` kapag sinusubukan ang isang package bago ito makarating sa default
branch.

Magbukas ng bagong agent session pagkatapos ng pag-install. Sa isang sinusuportahang desktop client,
ipinapakita rin ng marketplace ng repository ang plugin sa plugin browser.
Kung hindi lumitaw ang mga pagbabago, i-reload ang client ayon sa mga tagubilin sa dokumentasyon nito tungkol sa plugin.

### Iba pang client na sumusuporta sa Agent Skills

Kopyahin ang buong `plugins/co-op-translator/skills/co-op-translator` direktoryo
papunta sa lokasyon ng skill na sinusuportahan ng iyong client. Panatilihin ang `references/` kasama ng
`SKILL.md`. Sundin ang mga tagubilin sa pag-install ng client; hindi garantiya na ilo-load ng client ang isang skill
dahil lamang inilagay ito sa kung saan sa isang repository.

Para sa mga client na gumagamit ng MCP, ang umiiral na [MCP server](mcp.md) ay nagbibigay ng kaparehong
translation API. I-configure ito nang hiwalay kung tool call ang gusto mo sa halip na
mga lokal na Python command.

## Hilingin sa agent na magsalin

Para sa tahasang unang paggamit ng Codex plugin:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Itinuturing ng Codex na `plugin-name:skill-name`ang mga skill ng plugin. Kung kinopya mo naman ang
standalone skill, ito ang pangalan nito: `co-op-translator`. Gamitin ang pangalang ipinapakita ng
skill picker ng iyong client.

Pagkatapos, subukan ang isang kahilingang hindi binabanggit ang pangalan ng produkto:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Pinapahintulutan ng skill ang di-tahasang pagtawag dito. Nakadepende sa
host, kahilingan, at iba pang available na skill kung pipiliin ito. Ginagawang
available ng pag-install ang skill; hindi nito ginagarantiyang pipiliin ito sa bawat kahilingan para sa pagsasalin.

## Piliin kung sino ang tatawag sa model

| Mode | Ano ang nangyayari | Mga credential |
| --- | --- | --- |
| Batch ng repository | Tinutuklas ng Co-op Translator ang mga file, tumatawag sa isang provider, at nagsusulat ng mga salin at metadata para sa pagiging napapanahon. | [Azure OpenAI, OpenAI, o Anthropic](configuration.md) |
| Content na tinutulungan ng agent | Isinasalin ng host agent ang inihandang mga bahagi ng Markdown o notebook; muling binubuo ng Co-op Translator ang content. | Walang hiwalay na LLM key para sa Co-op Translator |
| Pagsusuri o dry run | Sinusuri ng Co-op Translator ang mga lokal na file o tinatantiya ang gagawing trabaho. | Walang credential para sa provider |

Hindi nagbibigay ang subscription ng agent ng mga credential para sa provider para sa mga batch ng
repository. Hindi gumagawa ng metadata para sa repository sync ang content na tinutulungan ng agent.
Gumagamit pa rin ng model usage ng host agent ang pagsasaling tinutulungan ng agent.
Ginagamit ng mga batch ng repository ang billing at quota ng naka-configure na provider. Hindi tumatawag sa model para sa pagsasalin ang pagsusuri at
dry run, bagaman ginagamit pa rin ang allowance ng agent kapag hiniling mo rito na patakbuhin ang mga ito
.
Gumagamit ang pagsasalin ng teksto sa larawan ng [naka-configure na image provider](configuration.md#azure-ai-vision). Tingnan ang [API](api.md) at [mga halimbawa ng MCP](mcp.md) para sa eksaktong mga kontrata.

Muling isinasalin ng karaniwang synchronization ang mga lipas na file at maaari nitong mapalitan ang mga salitang tinanggap na ng
tao. Suriin ang diff. Maaaring gamitin ng mga integration na nagpapanatili ng mga tinanggap na pagbabago ang opsyonal na
provider ng [estado ng pagsasalin](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Gawing nakikita ang workflow sa repository na gagamit nito

Kung ginagamit na ng iyong repository ang Co-op Translator, magdagdag ng maikling tagubilin sa
gabay para sa agent na talagang binabasa ng iyong client. Halimbawa:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Pahiwatig ito sa pagruruta para sa repository na iyon. Hindi nito ini-install ang package o
nirerehistro ang skill sa buong sistema.

## Pagtuklas bago ang pag-install

Magkakahiwalay na hakbang ang mga ito:

1. **Hanapin ang proyekto.** Nagbibigay sa mga agent ng paraan para makita ang Co-op Translator ang mahahanap na dokumentasyon, metadata ng package, mga link mula sa
   mga repository na gagamit nito, at isang pampublikong listahan ng direktoryo.
   para matuklasan nila ang Co-op Translator.
2. **I-install o paganahin ang integration.** Nilo-load ng user o agent ang skill sa pamamagitan ng
   isang sinusuportahang paraan ng pag-install.
3. **Piliin ito para sa isang gawain.** Nakikita ng host ang paglalarawan nito at maaari niya itong piliin para sa
   kahilingang angkop dito.

Hindi sapat ang pagbabago sa README para matuklasan at mai-install ng bawat agent ang isang tool. Ang
marketplace ng repository ay paraan ng pamamahagi, hindi pampublikong listahan ng direktoryo.
Nangangailangan ng hiwalay na pagsusumite at pagsusuri ang paglalathala sa pampublikong direktoryo. Tingnan ang
[pagpapanatili ng plugin](agent-plugin-maintenance.md) para sa packaging at validation.