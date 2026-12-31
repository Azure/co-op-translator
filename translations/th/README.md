# Co-op Translator

ดูแลเอกสาร GitHub หลายภาษาให้เป็นปัจจุบันเมื่อเนื้อหาต้นฉบับมีการเปลี่ยนแปลง

Co-op Translator ตรวจจับการเปลี่ยนแปลงของเนื้อหาต้นฉบับ อัปเดตคำแปลที่ล้าสมัย และคงลิงก์กับโครงสร้างของ Markdown, Jupyter notebooks และรูปภาพไว้

**ใช้เอเจนต์ AI?** ติดตั้ง [ทักษะ Co-op Translator](./docs/agents.md) เพื่อแปลเอกสารใน repository ซิงค์ไฟล์ที่เปลี่ยนแปลง และตรวจทานผลลัพธ์ ใช้เมื่อมีหลายภาษา เอกสารที่เชื่อมโยงกัน หรือการอัปเดตเป็นประจำที่ต้องใช้เวิร์กโฟลว์ซึ่งทำซ้ำได้

แปล Markdown และ notebooks ด้วย **Azure OpenAI, OpenAI หรือ Anthropic**. การแปลรูปภาพใช้ **GPT-6.1 Terra บน Azure OpenAI**. ระบบอ่านและแปลข้อความในคำขอเดียว จากนั้น renderer ที่มีอยู่จะวางข้อความลงบนรูปภาพต้นฉบับ [กำหนดค่า Terra หรือเลือก Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

เมื่อกำหนดค่าข้อมูลประจำตัวของ Document Intelligence แล้ว หากการตอบกลับรูปภาพจาก Azure OpenAI ไม่ถูกต้อง ระบบจะลองใหม่สำหรับรูปภาพและภาษานั้น โดยใช้ OCR และการแปลข้อความแยกกัน

> [!WARNING]
> **อัปเกรดจาก 0.24.x** — เมื่อไม่ได้เลือกผู้ให้บริการรูปภาพ การประมวลผลรูปภาพจะส่งรูปภาพเต็มไปยัง Azure OpenAI ในตอนนี้ ให้กำหนดค่า deployment ของ Terra ก่อนอัปเกรด หรือตั้งค่า `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` เพื่อใช้ OCR แยกต่างหาก หากต้องการใช้ผู้ให้บริการเดิมชั่วคราว ให้ตั้งค่า `azure_computer_vision` อย่างชัดเจน Microsoft จะ [ยุติ Image Analysis 4.0 ในวันที่ 25 กันยายน 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)การประมวลผลเฉพาะข้อความจะไม่ได้รับผลกระทบ

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![แพ็กเกจ Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![คอนเทนเนอร์: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![ใบอนุญาต: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![ยอดดาวน์โหลดรายเดือน](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[เริ่มต้นใช้งาน](#get-started)** · **[ดู repository จริง](#see-co-op-translator-in-real-repositories)** · **[อ่านเอกสารประกอบ](https://azure.github.io/co-op-translator/)**

## ดูผลลัพธ์ แล้วลองใช้งาน

ดูการใช้งาน Co-op Translator ใน **AI Agents for Beginners**: ส่วน README เดียวกันทั้งภาษาอังกฤษและภาษาเกาหลี

| ภาษาอังกฤษ | ภาษาเกาหลี |
| --- | --- |
| [![README ภาษาอังกฤษ: เริ่มต้นใช้งาน](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README ภาษาเกาหลี: เริ่มต้นใช้งาน](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[ต้นฉบับภาษาอังกฤษ](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [คำแปลภาษาเกาหลี](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[ลองตัวอย่างการแปลขนาดเล็ก](./docs/first-translation.md)**: ดูตัวอย่างไฟล์ Markdown สองไฟล์โดยไม่ต้องใช้ข้อมูลประจำตัว แปลไฟล์เหล่านั้น แก้ไขต้นฉบับ แล้วตรวจสอบ diff ของคำแปลและผลการตรวจทาน

CLI จะอัปเดตไฟล์ที่เปลี่ยนแปลง และข้ามคำแปลที่ไม่มีการเปลี่ยนแปลง

**การแก้ไขคำแปลด้วยตนเอง?** เมื่อแหล่งข้อมูลเปลี่ยนแปลง เวิร์กโฟลว์ CLI และ Actions เริ่มต้นจะแปลไฟล์ที่ได้รับผลกระทบใหม่ทั้งไฟล์ และอาจเขียนทับข้อความที่คุณปรับแก้ ตรวจทานการอัปเดตแต่ละครั้งก่อน merge การคงการแก้ไขของมนุษย์ที่ยอมรับแล้วในระดับบล็อก Markdown ต้องใช้ตัวเลือกเสริม [ผู้ให้บริการสถานะการแปลสำหรับ Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

การผสานรวม Python สามารถเลือก [deployment ของ Azure แยกต่างหากสำหรับการกู้คืน Markdown](./docs/api.md#configure-markdown-recovery-models).

## ทำไมต้อง Co-op Translator?

การแปลยังไม่เสร็จสิ้นเมื่อโมเดลส่งข้อความกลับมา เอกสารระดับ repository จำเป็นต้องครบถ้วน ใช้งานนำทางได้ และซิงค์ให้ตรงกันหลังจากแหล่งข้อมูลเปลี่ยนแปลงทุกครั้ง

| ปัญหา | Co-op Translator ช่วยได้อย่างไร |
| --- | --- |
| เนื้อหาต้นฉบับเปลี่ยนแปลงอยู่เสมอ | แฮชของแหล่งข้อมูลและ metadata ที่กำหนดขอบเขตตามภาษาช่วยระบุไฟล์ที่ล้าสมัยและข้ามคำแปลที่ไม่มีการเปลี่ยนแปลง |
| เอกสารยาวเกินกว่าจะรับมือได้อย่างน่าเชื่อถือด้วยการตอบกลับครั้งเดียวจากโมเดล | แบ่ง Markdown เป็นส่วนขนาดเหมาะสม พร้อมลองใหม่และแบ่งส่วนอีกครั้งสำหรับส่วนที่ล้มเหลว |
| โมเดลอาจเปลี่ยนโครงสร้าง Markdown หรือปลายทางของลิงก์ | การตรวจสอบโครงสร้างและการป้องกันโดยใช้ parser ช่วยรักษา URL, โค้ด และโครงสร้าง Markdown |
| ลิงก์ต้องสอดคล้องกับโครงสร้างต้นไม้ของ repository ที่แปลแล้ว | ระบบจะเขียนลิงก์สัมพัทธ์สำหรับ Markdown, notebooks, รูปภาพ และไฟล์ README ใหม่ให้สอดคล้องกับ `translations/<lang>/...`. |
| repository มีเนื้อหามากกว่าข้อความทั่วไป | เวิร์กโฟลว์เดียวรองรับ Markdown, Jupyter notebooks, ข้อความในรูปภาพ และการตรวจทานระดับ repository |

## ดูการใช้งาน Co-op Translator ใน repository จริง

มีการใช้ Co-op Translator ใน repository ด้านการเรียนรู้โอเพนซอร์สของ Microsoft ซึ่งประกอบด้วยบทเรียน ตัวอย่างโค้ด ลิงก์ notebooks และไฟล์ประกอบ

| Repository | คำแปล |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [เรียกดูคำแปล](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [เรียกดูคำแปล](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [เรียกดูคำแปล](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>สำรวจ repository การเรียนรู้หลายภาษาเพิ่มเติมของ Microsoft</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## เริ่มต้นใช้งาน

ติดตั้ง Co-op Translator และดูตัวอย่างงานได้โดยไม่ต้องกำหนดค่าข้อมูลประจำตัวของผู้ให้บริการ:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

กำหนดค่า [ข้อมูลประจำตัวของ Azure OpenAI, OpenAI หรือ Anthropic](./docs/configuration.md)จากนั้นเรียกใช้การแปลและการตรวจทานแบบกำหนดผลลัพธ์ได้แน่นอน:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

สำหรับการใช้งานครั้งแรก ให้เริ่มที่ [เลือกเวิร์กโฟลว์ของคุณ](./docs/workflows.md)เปรียบเทียบการแปลในเครื่อง การทำงานอัตโนมัติด้วย Python, GitHub Actions, คอนเทนเนอร์ และการผสานรวมกับเอเจนต์หรือเครื่องมือแก้ไข

สำหรับเว็บไซต์เอกสารที่ใช้โฟลเดอร์คำแปลแบบกำหนดเอง ให้ใช้
`translate -r docs --translations-dir i18n -l "ko" -md` เพื่อเขียนไปยัง
`docs/i18n/ko/`ดู [ข้อมูลอ้างอิง CLI](./docs/cli.md#common-examples) เกี่ยวกับกฎของพาธ

สำหรับชุดข้อความขนาดใหญ่ ให้ใช้ `translate -l "ko ja" -md --concurrency 4` เพื่อประมวลผลการแปลไฟล์ได้สูงสุดสี่/ภาษาในครั้งเดียว ค่าเริ่มต้นคือหนึ่ง ดู [การทำงานพร้อมกันของข้อความ](./docs/cli.md#text-concurrency) เพื่อดูขอบเขตและวิธีใช้งาน

ต้องการสร้าง pull request สำหรับคำแปลก่อนหรือไม่ ทำตาม [สร้าง PR คำแปล README ครั้งแรกของคุณ](./docs/github-actions.md#your-first-readme-translation-pr): เลือกหนึ่งภาษา ดูตัวอย่างงาน จากนั้นสร้างและตรวจทานคำแปล README ก่อน merge ไม่จำเป็นต้องตั้งค่าบริการรูปภาพ

## วิธีการทำงาน

1. **วางแผน:** สแกน repository ปรับรหัสภาษาให้เป็นมาตรฐาน และระบุเนื้อหาต้นฉบับใหม่หรือที่ล้าสมัย
2. **แปล:** ประมวลผล Markdown, เซลล์ใน notebooks และข้อความในรูปภาพด้วยผู้ให้บริการที่กำหนดค่าไว้ เอเจนต์โฮสต์ MCP สามารถแปล Markdown และส่วนของ notebooks ได้
3. **รักษาโครงสร้าง:** ปกป้องโค้ดและปลายทาง URL จากนั้นเขียนพาธสัมพัทธ์ใหม่ให้สอดคล้องกับโครงสร้างต้นไม้ของ repository ที่แปลแล้ว
4. **ติดตามและตรวจทาน:** บันทึก metadata ที่กำหนดขอบเขตตามภาษา เพื่อให้การเรียกใช้ครั้งต่อไปข้ามไฟล์ที่ไม่มีการเปลี่ยนแปลง และรายงานคำแปลที่ขาดหาย ล้าสมัย หรือมีโครงสร้างไม่ครบถ้วน

เนื้อหาที่แปลแล้วจะยังอยู่ใน repository เพื่อให้ตรวจทาน กำหนดเวอร์ชัน และอัปเดตไปพร้อมกับแหล่งข้อมูลได้

ไฟล์ต้นฉบับและเซลล์ใน notebooks ใช้ SHA-256 ในตอนนี้ เมื่ออัปเกรด metadata แบบ MD5 เก่าจะทำให้คำแปลถูกระบุว่าล้าสมัยหนึ่งครั้ง ดูตัวอย่างไฟล์ที่ได้รับผลกระทบด้วย `translate -l "ko" -md --dry-run` ก่อนเรียกใช้การแปลเป็นชุดที่มีค่าใช้จ่าย

metadata ที่กำหนดขอบเขตตามภาษาจะติดตามความใหม่ของคำแปล อ่านเพิ่มเติมเกี่ยวกับ [การจัดการคำแปลในฐานะอาร์ติแฟกต์ซอฟต์แวร์ที่มีการกำหนดเวอร์ชัน](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## เลือกอินเทอร์เฟซของคุณ

| อินเทอร์เฟซ | เหมาะสำหรับ | คู่มือ |
| --- | --- | --- |
| CLI | การทำงานกับ repository ในเครื่องและสคริปต์ | [ข้อมูลอ้างอิง CLI](./docs/cli.md) |
| Python API | แอปพลิเคชันและการทำงานอัตโนมัติแบบกำหนดเอง | [Python API](./docs/api.md) |
| เซิร์ฟเวอร์ MCP | เวิร์กโฟลว์สำหรับเอเจนต์และเครื่องมือแก้ไข รวมถึงการแปล Markdown และส่วนของ notebooks โดยเอเจนต์โฮสต์ | [เซิร์ฟเวอร์ MCP](./docs/mcp.md) |
| GitHub Actions | การแปล repository ใน CI | [GitHub Actions](./docs/github-actions.md) |
| คอนเทนเนอร์ | การเรียกใช้ CLI แบบแยกสภาพแวดล้อมหรือทำซ้ำได้ | [เรียกใช้อย่างรวดเร็ว](#container) |

### คอนเทนเนอร์

เรียกใช้คอนเทนเนอร์อย่างรวดเร็วด้วย Bash หรือ Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

เรียกใช้คอนเทนเนอร์อย่างรวดเร็วด้วย PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## ได้รับการนำเสนอโดย Microsoft

- **ซีรีส์ The Future of AI ของ Microsoft:** [ปลดล็อกการทำงานร่วมกันทั่วโลกด้วย Co-op Translator: ทำให้การแปล Markdown และรูปภาพเป็นอัตโนมัติโดยใช้ Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **เผยแพร่โดย Microsoft:** [ปลดล็อกการเข้าถึงหลายภาษาด้วย Co-op Translator: กรณีศึกษาของ Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [ปลดล็อกความเชี่ยวชาญด้านหลายภาษา: เจาะลึก Co-op Translator ด้วย Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![เผยแพร่โดย Microsoft: Co-op Translator และ Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## กรณีศึกษาและเจาะลึกด้านวิศวกรรม

### กรณีศึกษา

- [ทำให้การแปล Markdown และรูปภาพเป็นอัตโนมัติด้วย Co-op Translator: กรณีศึกษาของ Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [แปลหลักสูตร AI และ ML for Beginners ได้ภายในเวลาไม่ถึงหนึ่งวัน](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### เจาะลึกด้านวิศวกรรม

- [ทบทวนแนวทางการแปลเอกสาร: มองคำแปลเป็นสินทรัพย์ซอฟต์แวร์ที่มีการกำหนดเวอร์ชัน](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [แก้ไข Markdown ที่เสียหายจากการแปลด้วย AI: เสริมความแข็งแกร่งให้ไปป์ไลน์ระดับโปรดักชัน](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## เอกสารประกอบ

- [เว็บไซต์เอกสารประกอบ](https://azure.github.io/co-op-translator/)
- [เลือกเวิร์กโฟลว์ของคุณ](./docs/workflows.md)
- [การกำหนดค่า](./docs/configuration.md)
- [การตั้งค่า Azure AI](./docs/azure-ai-setup.md)
- [ข้อมูลอ้างอิง CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [เซิร์ฟเวอร์ MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [เทมเพลตภาษา README](./docs/readme-languages-template.md)
- [ภาษาที่รองรับ](./docs/supported-languages.md)
- [การแก้ไขปัญหา](./docs/troubleshooting.md)

### คู่มือเฉพาะของ Microsoft

> [!NOTE]
> สำหรับผู้ดูแล repository “For Beginners” ของ Microsoft เท่านั้น

- [การอัปเดตรายการ “หลักสูตรอื่นๆ”](./docs/microsoft-beginners.md)

## ภาษาที่รองรับและการโคลน

Co-op Translator รองรับรหัสภาษาและรหัสภาษาตามภูมิภาคมากกว่า 50 รายการ ขยายส่วนนี้เพื่อเรียกดูไฟล์ README ที่แปลแล้ว และดูวิธีโคลน repository โดยไม่รวมไฟล์ทรัพยากรการแปล

<details>
<summary>ดูภาษาที่รองรับและคำแนะนำ sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ภาษาอาหรับ](../ar/README.md) | [ภาษาเบงกาลี](../bn/README.md) | [ภาษาบัลแกเรีย](../bg/README.md) | [ภาษาพม่า (เมียนมา)](../my/README.md) | [ภาษาจีน (ตัวย่อ)](../zh-CN/README.md) | [ภาษาจีน (ตัวเต็ม ฮ่องกง)](../zh-HK/README.md) | [ภาษาจีน (ตัวเต็ม มาเก๊า)](../zh-MO/README.md) | [ภาษาจีน (ตัวเต็ม ไต้หวัน)](../zh-TW/README.md) | [ภาษาโครเอเชีย](../hr/README.md) | [ภาษาเช็ก](../cs/README.md) | [ภาษาเดนมาร์ก](../da/README.md) | [ภาษาดัตช์](../nl/README.md) | [ภาษาเอสโตเนีย](../et/README.md) | [ภาษาฟินแลนด์](../fi/README.md) | [ภาษาฝรั่งเศส](../fr/README.md) | [ภาษาเยอรมัน](../de/README.md) | [ภาษากรีก](../el/README.md) | [ภาษาฮีบรู](../he/README.md) | [ภาษาฮินดี](../hi/README.md) | [ภาษาฮังการี](../hu/README.md) | [ภาษาอินโดนีเซีย](../id/README.md) | [ภาษาอิตาลี](../it/README.md) | [ภาษาญี่ปุ่น](../ja/README.md) | [ภาษากันนาดา](../kn/README.md) | [ภาษาเขมร](../km/README.md) | [ภาษาเกาหลี](../ko/README.md) | [ภาษาลิทัวเนีย](../lt/README.md) | [ภาษามลายู](../ms/README.md) | [ภาษามาลายาลัม](../ml/README.md) | [ภาษามราฐี](../mr/README.md) | [ภาษาเนปาล](../ne/README.md) | [ภาษาไนจีเรียนพิดจิน](../pcm/README.md) | [ภาษานอร์เวย์](../no/README.md) | [ภาษาเปอร์เซีย (ฟาร์ซี)](../fa/README.md) | [ภาษาโปแลนด์](../pl/README.md) | [ภาษาโปรตุเกส (บราซิล)](../pt-BR/README.md) | [ภาษาโปรตุเกส (โปรตุเกส)](../pt-PT/README.md) | [ภาษาปัญจาบี (อักษรคุรมุขี)](../pa/README.md) | [ภาษาโรมาเนีย](../ro/README.md) | [ภาษารัสเซีย](../ru/README.md) | [ภาษาเซอร์เบีย (อักษรซีริลลิก)](../sr/README.md) | [ภาษาสโลวัก](../sk/README.md) | [ภาษาสโลวีเนีย](../sl/README.md) | [ภาษาสเปน](../es/README.md) | [ภาษาสวาฮีลี](../sw/README.md) | [ภาษาสวีเดน](../sv/README.md) | [ภาษาตากาล็อก (ฟิลิปิโน)](../tl/README.md) | [ภาษาทมิฬ](../ta/README.md) | [ภาษาเตลูกู](../te/README.md) | [ภาษาไทย](./README.md) | [ภาษาตุรกี](../tr/README.md) | [ภาษายูเครน](../uk/README.md) | [ภาษาอูรดู](../ur/README.md) | [ภาษาเวียดนาม](../vi/README.md)

> **ต้องการโคลนเฉพาะในเครื่อง?**
>
> ที่เก็บข้อมูลนี้มีคำแปลมากกว่า 50 ภาษา ซึ่งทำให้ขนาดดาวน์โหลดเพิ่มขึ้นอย่างมาก หากต้องการโคลนโดยไม่รวมคำแปล ให้ใช้ sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> วิธีนี้จะให้ทุกสิ่งที่จำเป็นสำหรับการเรียนจบหลักสูตร พร้อมดาวน์โหลดได้รวดเร็วยิ่งขึ้น
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## การมีส่วนร่วม

รู้ภาษาหนึ่งภาษาและพบปัญหาในการแปลใช่ไหม [ร่วมสร้างผลงานครั้งแรกโดยไม่ต้องเขียนโค้ด](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ด้วยการแบ่งปันตัวอย่างหรือทบทวนคำแก้ไขที่เสนอ

ดู [CONTRIBUTING.md](./CONTRIBUTING.md) สำหรับการตั้งค่าสภาพแวดล้อมการพัฒนา แนวทางการเขียนโค้ด และคำแนะนำเกี่ยวกับ pull request

[![ผู้มีส่วนร่วมใน co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## จรรยาบรรณ

โครงการนี้ได้นำ [จรรยาบรรณสำหรับโอเพนซอร์สของ Microsoft](https://opensource.microsoft.com/codeofconduct/).
หากต้องการข้อมูลเพิ่มเติม โปรดดู [คำถามที่พบบ่อยเกี่ยวกับจรรยาบรรณ](https://opensource.microsoft.com/codeofconduct/faq/) หรือติดต่อ [opencode@microsoft.com](mailto:opencode@microsoft.com) หากมีคำถามหรือข้อคิดเห็นเพิ่มเติม

## AI ที่มีความรับผิดชอบ

Microsoft มุ่งมั่นที่จะช่วยให้ลูกค้าใช้ผลิตภัณฑ์ AI ของเราอย่างมีความรับผิดชอบ แบ่งปันสิ่งที่เราได้เรียนรู้ และสร้างความร่วมมือบนพื้นฐานของความไว้วางใจผ่านเครื่องมือต่าง ๆ เช่น Transparency Notes และ Impact Assessments แหล่งข้อมูลเหล่านี้จำนวนมากดูได้ที่ [https://aka.ms/RAI](https://aka.ms/RAI).
แนวทางของ Microsoft ในการใช้ AI อย่างมีความรับผิดชอบตั้งอยู่บนหลักการ AI ของเรา ได้แก่ ความเป็นธรรม ความน่าเชื่อถือและความปลอดภัย ความเป็นส่วนตัวและการรักษาความปลอดภัย การไม่แบ่งแยก ความโปร่งใส และความรับผิดชอบ

โมเดลภาษาธรรมชาติ รูปภาพ และเสียงขนาดใหญ่ เช่น โมเดลที่ใช้ในตัวอย่างนี้ อาจทำงานในลักษณะที่ไม่เป็นธรรม ไม่น่าเชื่อถือ หรือไม่เหมาะสม ซึ่งอาจก่อให้เกิดอันตรายได้ โปรดอ่าน [หมายเหตุด้านความโปร่งใสของบริการ Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) เพื่อทำความเข้าใจความเสี่ยงและข้อจำกัด

แนวทางที่แนะนำในการลดความเสี่ยงเหล่านี้คือการรวมระบบความปลอดภัยไว้ในสถาปัตยกรรมของคุณ เพื่อให้สามารถตรวจจับและป้องกันพฤติกรรมที่เป็นอันตรายได้ [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) มอบชั้นการป้องกันที่เป็นอิสระ ซึ่งสามารถตรวจจับเนื้อหาที่ผู้ใช้สร้างและ AI สร้างขึ้นซึ่งเป็นอันตรายในแอปพลิเคชันและบริการได้ Azure AI Content Safety มี API สำหรับข้อความและรูปภาพที่ช่วยให้คุณตรวจจับเนื้อหาที่เป็นอันตรายได้ นอกจากนี้ เรายังมี Content Safety Studio แบบโต้ตอบ ซึ่งช่วยให้คุณดู สำรวจ และทดลองใช้โค้ดตัวอย่างสำหรับตรวจจับเนื้อหาที่เป็นอันตรายในสื่อต่าง ๆ ได้ เอกสารต่อไปนี้ [เอกสารเริ่มต้นใช้งานด่วน](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) แนะนำวิธีส่งคำขอไปยังบริการ

อีกประเด็นหนึ่งที่ควรคำนึงถึงคือประสิทธิภาพโดยรวมของแอปพลิเคชัน สำหรับแอปพลิเคชันแบบหลายสื่อและหลายโมเดล เราถือว่าประสิทธิภาพหมายถึงการที่ระบบทำงานตามที่คุณและผู้ใช้คาดหวัง ซึ่งรวมถึงการไม่สร้างผลลัพธ์ที่เป็นอันตรายด้วย สิ่งสำคัญคือการประเมินประสิทธิภาพของแอปพลิเคชันโดยรวมโดยใช้ [เมตริกคุณภาพการสร้างเนื้อหา ความเสี่ยง และความปลอดภัย](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

คุณสามารถประเมินแอปพลิเคชัน AI ในสภาพแวดล้อมการพัฒนาของคุณโดยใช้ [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)ไม่ว่าจะใช้ชุดข้อมูลทดสอบหรือเป้าหมาย ก็สามารถวัดผลลัพธ์ที่แอปพลิเคชัน AI เชิงกำเนิดของคุณสร้างขึ้นในเชิงปริมาณได้ ด้วยตัวประเมินในตัวหรือตัวประเมินแบบกำหนดเองที่คุณเลือก หากต้องการเริ่มต้นประเมินระบบด้วย prompt flow sdk ให้ทำตาม [คู่มือเริ่มต้นใช้งานด่วน](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)เมื่อเรียกใช้การประเมินแล้ว คุณสามารถ [แสดงผลลัพธ์เป็นภาพใน Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## เครื่องหมายการค้า

โครงการนี้อาจมีเครื่องหมายการค้าหรือโลโก้ของโครงการ ผลิตภัณฑ์ หรือบริการต่าง ๆ การใช้เครื่องหมายการค้าหรือโลโก้ของ Microsoft ที่ได้รับอนุญาต
อยู่ภายใต้ข้อกำหนดและต้องเป็นไปตาม
[แนวทางเกี่ยวกับเครื่องหมายการค้าและแบรนด์ของ Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
การใช้เครื่องหมายการค้าหรือโลโก้ของ Microsoft ในโครงการฉบับแก้ไขต้องไม่ทำให้เกิดความสับสนหรือสื่อเป็นนัยว่า Microsoft ให้การสนับสนุน
การใช้เครื่องหมายการค้าหรือโลโก้ของบุคคลภายนอกอยู่ภายใต้นโยบายของบุคคลภายนอกนั้น

## ขอความช่วยเหลือ

หากพบปัญหาเกี่ยวกับโครงการ ให้เปิด [issue ใน GitHub](https://github.com/Azure/co-op-translator/issues)หากมีคำถามเกี่ยวกับการสร้างแอปพลิเคชัน AI ให้ใช้ช่องทางชุมชน Microsoft Foundry:

[![Discord ของ Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![ฟอรัมสำหรับนักพัฒนา Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)