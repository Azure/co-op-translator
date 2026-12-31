# Hibaelhárítás

Ezt az oldalt akkor használja, ha a fordítási futtatás váratlanul sikerül, konfigurálás közben meghiúsul, vagy ellenőrzést igénylő kimenetet állít elő.

## Kezdés

1. Először futtasson egy célzott parancsot, például ezt: `translate -l "ko" -md`.
2. Adja hozzá a `-d` kapcsolót a konzolos hibakeresési naplókhoz.
3. Adja hozzá a `-s` kapcsolót, hogy a hibakeresési naplók ide kerüljenek: `<root-dir>/logs/`.
4. A fordítás után futtassa a `co-op-review` parancsot a frissesség, a szerkezet és a helyi hivatkozások ellenőrzéséhez.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Konfigurációs hibák

### Nincs nyelvimodell-szolgáltató

Hiba:

```text
No language model configuration found.
```

Javítás:

- Konfigurálja az Azure OpenAI-t, az OpenAI-t vagy az Anthropicot.
- Ellenőrizze, hogy a változók abban a környezetben vannak-e beállítva, amelyben a parancs fut.
- Helyi használat esetén helyezze őket a `.env` fájlba a projekt gyökérkönyvtárában.

Lásd a(z) [Konfiguráció](configuration.md).

### Figyelmeztetés a képelemzés kivezetéséről

A figyelmeztetés azt jelenti, hogy a képek fordítása az Azure Vision Image Analysis 4.0 szolgáltatást használja. A Microsoft 2028. szeptember 25-én kivezeti ezt a szolgáltatást. A meglévő hívások a kivezetésig továbbra is működhetnek. [Válasszon helyette egy másik szolgáltatót](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) a helyi környezetében és a CI-munkafolyamataiban.

### Hiányzó képszolgáltatói hitelesítő adatok

- A Document Intelligence Read használatához állítsa be a `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` és a `AZURE_AI_SERVICE_ENDPOINT`.
- Az alapértelmezett GPT-6.1 Terra szolgáltató esetén ellenőrizze az Azure OpenAI hitelesítő adatait és az üzembe helyezést. Ha hiányzik az üzembe helyezés, ellenőrizze a `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` értéket a konfigurált erőforráson.
- Ha csak szöveget szeretne fordítani, használja a `-md`, `-nb` vagy mindkettőt.

### Érvénytelen kulcs vagy végpont

A tünetek közé tartozhat a `401`, a kitakart jogosultsági hibák vagy a végpont elérésével kapcsolatos hibák.

Javítás:

- Ellenőrizze, hogy a kulcs ahhoz az Azure-erőforráshoz tartozik-e, amelyhez a végpont is.
- Ha a `-img`.
- szolgáltatást használja, ellenőrizze, hogy az erőforrás támogatja-e a kiválasztott képszolgáltatót.
- Futtassa hibakeresési naplózással: `translate -l "ko" -md -d -s`.

## Egyetlen fájl sem lett lefordítva

Gyakori okok:

- A kiválasztott kapcsolók nem illenek a fájlokhoz.
- A lefordított fájlok már léteznek.
- A forrásfájlok kizárt könyvtárakban találhatók.
- A parancs nem a megfelelő projekt gyökérkönyvtárából fut.

Ellenőrzések:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Használja a `--root-dir` parancsot, ha a parancsot a projekt gyökérkönyvtárán kívülről futtatja.

## Váratlan hivatkozási viselkedés

A hivatkozások átírása a kiválasztott tartalomtípusoktól függ:

- `-nb` engedélyezve: a notebookokra mutató hivatkozások a lefordított notebookokra mutathatnak.
- `-nb` kizárva: a notebookokra mutató hivatkozások továbbra is a forrásnotebookokra mutathatnak.
- `-img` engedélyezve: a képekre mutató hivatkozások a lefordított képekre mutathatnak.
- `-img` kizárva: a képekre mutató hivatkozások továbbra is a forrásképekre mutathatnak.

Futtasson teljes tartalomfordítást, ha azt szeretné, hogy minden belső hivatkozás lehetőleg a lefordított kimenetre mutasson:

```bash
translate -l "ko" -md -nb -img
```

A fordítás után futtassa a hivatkozások ellenőrzését:

```bash
co-op-review -l "ko"
```

## Markdown-megjelenítési problémák

Ha a lefordított Markdown helytelenül jelenik meg:

- Ellenőrizze, hogy az előlapi metaadatblokk a következővel kezdődik és végződik: `---`.
- Ellenőrizze, hogy a kódblokkok jelölőinek száma megegyezik-e a forrás- és a lefordított fájlban.
- Futtassa a `co-op-review` parancsot a gyakori szerkezeti problémák felismeréséhez.
- Fordítsa újra az adott fájlt, ha a kimenet megsérült.

```bash
co-op-review -l "ko" --format github
```

## A GitHub Action lefutott, de nem jött létre pull request

Ha a `peter-evans/create-pull-request` azt jelzi, hogy az ág nem előzi meg az alapágat, akkor a munkafolyamat nem talált véglegesíthető fájlokat.

Lehetséges okok:

- A fordítási futtatás nem eredményezett változásokat.
- `.gitignore` kizárja a `translations/`, `translated_images/`vagy a lefordított notebookokat.
- `add-paths` nem egyezik a létrehozott kimeneti könyvtárakkal.
- A fordítási lépés idő előtt befejeződött.

Javítások:

1. Ellenőrizze, hogy a létrehozott fájlok megtalálhatók-e itt: `translations/` vagy itt: `translated_images/`.
2. Ellenőrizze, hogy a `.gitignore` nem hagyja-e figyelmen kívül a létrehozott kimeneteket.
3. Használjon egymással egyező `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Ideiglenesen adjon hozzá hibakeresési kapcsolókat a fordítási parancshoz:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Ellenőrizze, hogy a munkafolyamat engedélyei tartalmazzák-e a következőket:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Fordítási minőség

A gépi fordításokat embernek is ellenőriznie kellhet. Használja a `evaluate` értéket csak akkor, ha kísérleti minőségpontozást és alacsony megbízhatóságú fordítások javítására szolgáló munkafolyamatokat szeretne.

!!! Kísérleti
    `evaluate` szabályalapú és LLM-alapú ellenőrzéseket is használhat, a pontozási modellje és a metaadatok kezelésének módja pedig változhat. Ne vegye fel kötelező CI-ellenőrzési kapuk közé, kivéve, ha a munkafolyamata fel van készítve a változásokra.

A determinisztikus CI-ellenőrzésekhez használja inkább a `co-op-review` értéket.