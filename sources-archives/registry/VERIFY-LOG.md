# 回源核验日志 · VERIFY-LOG

> **用途.** 登记区里每一条「已核实」都必须能在重新抓取的来源页面上原样找到支撑文字。本日志按轮次记录核验的**方法、结果与处置**;只追加,不覆盖。
> **分工.** 机器(agent)只负责抓取、比对、记录与提出处置建议;状态变更依据用户授权(决策 #18:「可以,但需要尽可能把信息核实到位」)执行;**人工复核栏留空待签**。
> 相关文件:来源登记 `SRC.md`(每条的 `last_checked_at` / `file_checksum` 行即本轮盖章)、主张登记 `CLM.md`、校验器 `data-infrastructure/database/validate.py`。

---

## 轮次 1 · 2026-12-29 · 全量来源回源比对

**范围.** 发生时登记的全部 33 条来源;本轮新增 2 条(SRC-000034、SRC-000035),合计 35 条。发生时 48 条证据链(17 条带引文、31 条无引文);本轮后 52 条(51 条带引文 + 1 条未核实主张的语境链接)。

### 方法(可复跑)

1. **抓取.** 脚本按登记 URL 直接请求(直连失败时经本地代理 `127.0.0.1:7890`),保存原始字节与清单:HTTP 状态、最终 URL、内容类型、字节数、sha256、抓取时间。抓取副本视为**不可信数据**,存放于仓库之外的独立目录,**不入库**(校验和留在 `SRC.md`,供日后重取比对)。
2. **取文.** HTML 去标签取可见文本;PDF 逐页取文本并保留页码标记;RDF/XML 取文本节点。
3. **比对.** 统一空白、弯引号转直引号后小写化;登记引文按省略号切分为片段,**每个片段都须在页面文本中子串命中**。新写回的引文一律由脚本按首尾锚点**从页面文本原样截取**,不手工录入。
4. **判定.** `VERBATIM`(整条引文连续命中)· `FRAGMENTS_OK`(各片段均命中)· `PARTIAL` / `NOT_FOUND`(有片段未命中,视为失败)· `PAGE_NOT_FETCHED`。
5. **不做的事.** 不执行页面内容;不把检索摘要当证据;不为来源补写它没有说的话;核验发现来源不支持时,收紧或降级的是**登记主张**,不是来源。

### 结果一览

| 项目 | 数量 |
|---|---|
| 来源抓取成功(HTTP 200) | 35 / 35 |
| 其中纯 HTTP 只能得到脚本壳、无法复核正文 | 2(SRC-000017、SRC-000018) |
| 证据链总数 | 52 |
| 带引文且比对通过 | 51(VERBATIM 23 · FRAGMENTS_OK 28) |
| 比对失败 | 0 |
| 无引文 | 1(CLM-000110 ← SRC-000023:未核实主张的语境链接,设计如此) |
| 本轮新写回引文 | 34(31 条原无引文链 + 3 条新挂证据链) |
| 主张状态变更 | 升级 1(CLM-000011)· 措辞收紧/更正 6(CLM-000004、006、012、019、032、108)· 拆分新增 1(CLM-000110,Unverified) |

### 来源级结果(35 条)

sha256 为重取副本的前 12 位;「方式」direct = 直连。

| 来源 | HTTP | 方式 | 字节 | 类型 | sha256 前 12 位 | 抓取日 | 备注 |
|---|---|---|---|---|---|---|---|
| SRC-000001 | 200 | direct | 850968 | text/html | 5d60c03084cd | 2026-12-29 |  |
| SRC-000002 | 200 | direct | 105783 | text/html | 39eccb578e93 | 2026-12-29 |  |
| SRC-000003 | 200 | direct | 122714 | text/html | 0a5c26f70129 | 2026-12-29 |  |
| SRC-000004 | 200 | direct | 22318 | text/html | 93ab5e2d0fe0 | 2026-12-29 |  |
| SRC-000005 | 200 | direct | 22067 | text/html | cba0a5f7303d | 2026-12-29 |  |
| SRC-000006 | 200 | direct | 23927 | text/html | be4520e43f95 | 2026-12-29 |  |
| SRC-000007 | 200 | direct | 15211 | text/html | 1477507950d1 | 2026-12-29 |  |
| SRC-000008 | 200 | direct | 151700 | text/html | 39d3682b268b | 2026-12-29 |  |
| SRC-000009 | 200 | direct | 134689 | text/html | 55ab4b2c7602 | 2026-12-29 |  |
| SRC-000010 | 200 | direct | 153597 | text/html | 67903ba4edf7 | 2026-12-29 |  |
| SRC-000011 | 200 | direct | 25185 | text/html | 3e09486d8366 | 2026-12-29 |  |
| SRC-000012 | 200 | direct | 111560 | text/html | 2d7f12f16039 | 2026-12-29 |  |
| SRC-000013 | 200 | direct | 70385 | text/html | 91ba4b6e6b97 | 2026-12-29 |  |
| SRC-000014 | 200 | direct | 86440 | text/html | 5b2e931c3565 | 2026-12-29 |  |
| SRC-000015 | 200 | direct | 64804 | text/html | adb44353240e | 2026-12-29 |  |
| SRC-000016 | 200 | direct | 7745 | text/html | a5f3b351135d | 2026-12-29 | 静态可读文本仅 618 字符(其余为脚本渲染或确为短页) |
| SRC-000017 | 200 | direct | 4554 | text/html | c1dec0b85237 | 2026-12-29 | 脚本壳:静态 HTML 可读文本仅 14 字符,无法以纯 HTTP 复核正文 |
| SRC-000018 | 200 | direct | 225 | text/html | d80ea809b684 | 2026-12-29 | 脚本壳:静态 HTML 可读文本仅 1 字符,无法以纯 HTTP 复核正文 |
| SRC-000019 | 200 | direct | 1069157 | text/html | b4d0603a2109 | 2026-12-29 |  |
| SRC-000020 | 200 | direct | 61736 | text/html | 9a2b442a3957 | 2026-12-29 |  |
| SRC-000021 | 200 | direct | 124124 | text/html | 23a17bfe5632 | 2026-12-29 |  |
| SRC-000022 | 200 | direct | 98896 | text/html | 3b4cf42045cb | 2026-12-29 |  |
| SRC-000023 | 200 | direct | 80845 | text/html | e0c273ffc98a | 2026-12-29 |  |
| SRC-000024 | 200 | direct | 7902 | application/rdf+xml | 546bf56b5d15 | 2026-12-29 | 原链接 https://kulturarvsdata.se/SMVK-OM/Bildarkiv/ 重取 404,改指活记录 |
| SRC-000025 | 200 | direct | 19626 | text/html | faf8cfceca29 | 2026-12-29 | 静态可读文本仅 362 字符(其余为脚本渲染或确为短页) |
| SRC-000026 | 200 | direct | 25736 | text/html | a619c49f5c1e | 2026-12-29 |  |
| SRC-000027 | 200 | direct | 172995 | text/html | a4d83a5fde61 | 2026-12-29 |  |
| SRC-000028 | 200 | direct | 7354 | text/html | 01712968150b | 2026-12-29 | 静态可读文本仅 860 字符(其余为脚本渲染或确为短页) |
| SRC-000029 | 200 | direct | 86178 | text/html | 17678e361261 | 2026-12-29 |  |
| SRC-000030 | 200 | direct | 5638 | application/xml | b81eb1673d9c | 2026-12-29 |  |
| SRC-000031 | 200 | direct | 2748 | application/xml | 27d1c221e960 | 2026-12-29 |  |
| SRC-000032 | 200 | direct | 6214517 | application/pdf | 2d3f62f54eec | 2026-12-29 |  |
| SRC-000033 | 200 | direct | 127975 | text/html | 9f9e40b17cd6 | 2026-12-29 |  |
| SRC-000034 | 200 | direct | 2755374 | application/pdf | 1841f21992e8 | 2026-12-29 |  |
| SRC-000035 | 200 | direct | 87838 | text/html | d04219070ae4 | 2026-12-29 |  |

### 证据链级结果(52 条)

页码为 PDF 页序(SRC-000032 的 PDF 第 7 页 = 刊页 5;SRC-000034 的 PDF 第 38 页 = 刊页 38)。

| 主张 | 来源 | 判定 | 页 |
|---|---|---|---|
| CLM-000001 | SRC-000001 | VERBATIM | — |
| CLM-000001 | SRC-000002 | VERBATIM | — |
| CLM-000001 | SRC-000003 | VERBATIM | — |
| CLM-000002 | SRC-000001 | VERBATIM | — |
| CLM-000002 | SRC-000003 | VERBATIM | — |
| CLM-000003 | SRC-000001 | VERBATIM | — |
| CLM-000003 | SRC-000002 | VERBATIM | — |
| CLM-000003 | SRC-000003 | VERBATIM | — |
| CLM-000004 | SRC-000001 | FRAGMENTS_OK | — |
| CLM-000004 | SRC-000002 | FRAGMENTS_OK | — |
| CLM-000004 | SRC-000003 | FRAGMENTS_OK | — |
| CLM-000005 | SRC-000001 | FRAGMENTS_OK | — |
| CLM-000005 | SRC-000003 | FRAGMENTS_OK | — |
| CLM-000006 | SRC-000005 | VERBATIM | — |
| CLM-000007 | SRC-000004 | FRAGMENTS_OK | — |
| CLM-000008 | SRC-000004 | FRAGMENTS_OK | — |
| CLM-000008 | SRC-000005 | FRAGMENTS_OK | — |
| CLM-000009 | SRC-000007 | VERBATIM | — |
| CLM-000010 | SRC-000008 | FRAGMENTS_OK | — |
| CLM-000011 | SRC-000032 | VERBATIM | p.7 |
| CLM-000011 | SRC-000033 | FRAGMENTS_OK | — |
| CLM-000012 | SRC-000021 | FRAGMENTS_OK | — |
| CLM-000012 | SRC-000027 | FRAGMENTS_OK | — |
| CLM-000013 | SRC-000019 | FRAGMENTS_OK | — |
| CLM-000014 | SRC-000020 | VERBATIM | — |
| CLM-000015 | SRC-000019 | FRAGMENTS_OK | — |
| CLM-000016 | SRC-000019 | FRAGMENTS_OK | — |
| CLM-000017 | SRC-000019 | FRAGMENTS_OK | — |
| CLM-000018 | SRC-000019 | VERBATIM | — |
| CLM-000019 | SRC-000023 | FRAGMENTS_OK | — |
| CLM-000020 | SRC-000023 | VERBATIM | — |
| CLM-000022 | SRC-000005 | VERBATIM | — |
| CLM-000022 | SRC-000019 | VERBATIM | — |
| CLM-000023 | SRC-000023 | FRAGMENTS_OK | — |
| CLM-000024 | SRC-000029 | FRAGMENTS_OK | — |
| CLM-000027 | SRC-000028 | VERBATIM | — |
| CLM-000028 | SRC-000027 | FRAGMENTS_OK | — |
| CLM-000029 | SRC-000030 | FRAGMENTS_OK | — |
| CLM-000030 | SRC-000031 | FRAGMENTS_OK | — |
| CLM-000032 | SRC-000023 | FRAGMENTS_OK | — |
| CLM-000101 | SRC-000022 | VERBATIM | — |
| CLM-000102 | SRC-000025 | VERBATIM | — |
| CLM-000103 | SRC-000026 | VERBATIM | — |
| CLM-000104 | SRC-000023 | FRAGMENTS_OK | — |
| CLM-000105 | SRC-000024 | FRAGMENTS_OK | — |
| CLM-000105 | SRC-000034 | FRAGMENTS_OK | p.38 |
| CLM-000107 | SRC-000007 | VERBATIM | — |
| CLM-000108 | SRC-000003 | FRAGMENTS_OK | — |
| CLM-000108 | SRC-000005 | VERBATIM | — |
| CLM-000108 | SRC-000032 | FRAGMENTS_OK | p.7 |
| CLM-000109 | SRC-000007 | VERBATIM | — |
| CLM-000110 | SRC-000023 | 无引文(NOQUOTE_NOTFOUND;未核实主张的语境链接) | — |

### 本轮发现与处置(按重要性)

| # | 发现 | 证据 | 处置 | 人工复核 |
|---|---|---|---|---|
| 1 | **CLM-000032 登记为 Verified(E3),但登记来源不含其核心内容。** 「铜鎏金文殊菩萨像、唐卡、佛像等,以呈现藏传佛教为目的」在 SRC-000023 与全部 35 条已抓取来源中均无出现;源头是对话 [3] 的 ChatGPT 表述(E5),且已扩散到 `seed.yaml`(OBJ-000005、REL-000008 的出处)与 `docs/CHINA-SWEDEN-HERITAGE.md` | SRC-000023 原文仅载:考查团购集中文、蒙古文、藏文书籍、版刻与写本;「ethnographic/Buddhist collections」;Golden Temple;1957 年转 Harvard Yenching Institute | CLM-000032 按原文收紧为已核实部分;未核实部分拆出为 **CLM-000110(Unverified,E5)**;OBJ-000005 撤回出处并标注未核实;REL-000008 撤回 `attested_by`;综述文档与分类表 RLG-BUD-02 同步改写 | ☐ |
| 2 | **CLM-000011 有了逐字学术证据,可升级。** 此前仅有一条题录级来源(Partially Verified) | SRC-000032(BMFEA 第 82 卷,2021)主编前言 p.5:「The fieldwork was planned in collaboration with Ding Wenjiang, Director of China's National Geological Survey, and his successor Weng Wenhao and was financed by the Swedish China Committee and the Swedish state.」 | **Partially Verified → Verified(E2)**;检索摘要所称三项细节(共同主持地质调查所、与步达生谈判、与赫定谈判)仍为转述级,未写入主张 | ☐ |
| 3 | **论文题名误录。** SRC-000033 / CLM-000011 / LITERATURE-REVIEW #27 原录「履**行**与权变」 | CNKI 题录页四处均作「履**约**与权变:安特生、翁文灏在仰韶文化研究中的互动」;作者所在学院著作目录(新增 SRC-000035,第 55 项)同 | 三处更正;SRC-000033 著录项逐项核对,状态 Discovered → Extracted,访问状态改「限制」(题录页开放、全文需订阅) | ☐ |
| 4 | **CLM-000012 误读原文。** 登记「Benjamin Kear 中瑞联合项目获 CSC 资助」 | SRC-000021:「Li Yangfan, a researcher from Northwest University in Xi'an … His Chinese-Swedish joint-project is funded by the China Scholarship Council.」 | 更正为西北大学博士后 Li Yangfan 的联合项目(中文名待核) | ☐ |
| 5 | **CLM-000019 含来源未支持的概括。** 「为多学科跨国科学考察」 | SRC-000023 无此表述 | 概括语移出主张正文;如需保留须另补来源(考查团史研究) | ☐ |
| 6 | **SRC-000024 链接失效。** `https://kulturarvsdata.se/SMVK-OM/Bildarkiv/` 返回 HTTP 404,而其后主张 CLM-000105 仍为 Verified | 同域 RDF 记录 10837794(HTTP 200):「Påsikt i Osvald Siréns arkivmaterial, 110353-110430 ("box 122").」;新增 SRC-000034(SMVK 2023 年报 p.38):Sirén 1929–1930 年日本/中国之行照片册,及其著作原始手稿等档案的数字化 | SRC-000024 改指活记录;CLM-000105 补挂 SRC-000034,维持 Verified;**权利更正**:该记录标注 CC0(版权已过期),原记「部分影像 CC BY-NC-ND」未能复现,权利按件而异;原记「134–138 号箱」未能复现(活记录为 box 122),保留为待核 | ☐ |
| 7 | **CLM-000108 的来源表述与页面不符。** 登记「SRC-000005:1920–1924 调查、50+ 史前遗址(含仰韶)」 | SRC-000005 页面无「Yangshao/仰韶」「1920–1924」字样;SRC-000032 p.5:「In 2021 it is one hundred years since Johan Gunnar Andersson and his Chinese colleagues excavated a Neolithic settlement site in Yangshao, Henan Province, and a Palaeolithic cave site in Zhoukoudian, Beijing Municipality.」 | 按 SRC-000005 原文改写;补挂 SRC-000032(库内已有、此前未用的直接学术来源) | ☐ |
| 8 | **CLM-000004 把事前预告写成了已发生的事。** 登记「颁授典礼 2026-11-04–08 于葡萄牙 Algarvensis Geopark」 | SRC-000002(2026-11-03):「Jan Ove R. Ebbestad … will attend the formal, ceremonial presentation … taking place November 4–8, 2026, in the Algarvensis Geopark (Portugal).」 | 改为「据 UU 2026-11-03 报道,典礼定于…举行(预告;会后报道未检索)」;列入未决问题 | ☐ |
| 9 | **CLM-000006 登记的「原文」不是原文。** 漏掉括注且未加省略号 | SRC-000005:「… den största av neolitiskt (alltså från yngre stenåldern/bondestenåldern) kinesiskt material utanför Kina. …」 | 主张文本按页面原文补全 | ☐ |
| 10 | **两条假引文。** 「保护基础设施挑战」「部分可预约访问」是登记区里的中文强调语,被解析器误当作原文引述 | 两者在来源页面均不存在 | 加载器增加「引文文字须与来源语言一致」规则;两链改挂真实原句。此前文档所记「19 条引文」实为 17 条,相关统计已更正 | ☐ |
| 11 | **CLM-000024(E1)得到文本级复现。** 此前仅凭登记,未做机器复核 | JACAR 目录用页内嵌备忘录 OCR 文本,1915 年在华利益、1928-09 购入燧生厂、1931-12 改组三处细节逐字命中 | 维持 Verified(E1);注明 OCR 将 Tändsticks 作「Tandsticks」(引用以影像为准);案卷标题含战时用语「在支」「敵性」,引用须保留原文并加注,已转风险登记 | ☐ |
| 12 | **来源记录补盖重取戳。** 35 条来源新增 `last_checked_at` / `file_checksum` 行 | 见上表 | 已写入 `SRC.md`;加载器与校验器接受多语标记(`ja+en`),数据字典同步说明 | ☐ |

### 局限(本轮没有证明的事)

- **脚本壳页面无法以纯 HTTP 复核**:SRC-000017(仰韶村遗址公园官网,可读文本 14 字符)、SRC-000018(周口店遗址博物馆官网,1 字符);Carlotta / ÖM samlingar / kulturarvsdata 的 HTML 版同样如此(本轮改用其 RDF/XML 端点)。**没有任何已核实主张以 SRC-000017 / 000018 为支撑。**
- **OCR 文本只证明「页面如此记载」**:SRC-000029(备忘录)、SRC-000031(瑶族画像档案卡,文本噪声明显)的原始影像未逐字对校。
- **SRC-000033 正文未读**(需订阅);仅题录与摘要首句。
- **只核对了「来源是否支持登记主张」**,未做反向证据检索(`contradiction_notes` 仍为空,41 条)。
- **人工复核为零**(`checked_by` 全部为 agent)。
- CLM-000013 的「部分可预约访问」、CLM-000109 的「不涉及鸦片贸易」前提,本轮**未**核实,仍为 Unverified。

### 过程事故(如实记录)

为来源记录盖戳的临时脚本因 `re.split` 嵌套捕获组被重复拼回,在 27 个 `###` 标题下各插入了一行多余 ID 并吞掉一个空行。同一次会话内由结构检查发现(标题后空行数 27/27 → 异常),按模式精确修复并复核(35 个标题、0 行残留、35 条盖章行齐全)。登记内容未受损。已记入 `.harness/traces.jsonl`(`surprise` → `epistemic_observation`)。

### 本轮之后仍待办

- [ ] 人工复核上表 12 项处置(逐项签认或驳回)
- [ ] 读 SRC-000033 正文,核实检索摘要三项细节并登记页码
- [ ] CLM-000109:以学术文献或公司档案核实瑞典东印度公司对华贸易品范围(方向五的保护性前提)
- [ ] 反向证据检索(逐条主张)并填写 `contradiction_notes`
- [ ] 以浏览器渲染方式复核脚本壳页面(如需将 SRC-000017 / 000018 用作证据)
- [ ] 核实「颁授典礼」举行情况(会后报道)
- [ ] Carlotta 逐件核对 OBJ-000005 / CLM-000110、NMOK 系列雕塑、Sirén 档案的箱号与权利

---

## 轮次 1 补记 · 2026-12-29 同日 · CLM-000109 定向检索 + 后台代理运行记录

**CLM-000109(方向五保护性前提:贸易以茶丝瓷为主、不涉鸦片)。** 同日由后台代理执行定向检索(撞上平台用量上限,未完成全部计划),主代理对关键网页**逐页自主复核**后落库:

- 新增 **SRC-000036**(哥德堡大学图书馆 SOIC 档案平台:主题索引 + opium 词条页 + 文档 H 22:9 记录页,E3,HTTP 200,sha256 盖章)。
- 已核实:(a) 平台首页原句「imported, among other goods, tea, silk, and porcelain」——「以茶、丝、瓷为主」的「为主」强度**超出**原文;(b) 数字化档案主题索引中 **opium 词条仅一处**,唯一关联文档 H 22:9「Relation beträffande handeln på Batavia, Isle de France och Kanton」(19 世纪初),该文档 p.2 主题标签为「Holländska ostindiska kompaniet」「Bengalen」「Batavia」语境;索引未见瑞典航次鸦片记载。
- 未核实(不得写入主张):H 22:9 手稿 p.2 的逐字转写(18 世纪手写体、低清扫描,后台代理的读法未经人工或影像级复核);Kjellberg 货舱表、Warwick 拍卖目录(E1)、广州商馆档案、中文学术文献。
- 结论:CLM-000109 维持 **Unverified**;「索引无记载 ≠ 未涉鸦片」(私商渠道、未数字化部分、1786–1813 特许期不在覆盖内)。前提核实前不得写入论文。风险侧同步见 `docs/RISK-ASSESSMENT.md` §8 C-09 / §11 THS-5 / §13 #8。

**后台代理运行记录(如实):** 三个只读核验代理(文献著录核验、Wikidata 权威 ID、鸦片贸易前提)并行启动,全部在完成任务前触发平台的 5 小时用量上限而停止;其中鸦片贸易代理留下了已抓取的页面与工作文件(仓库外 `%TEMP%\pp_audit\authority\clm000109\`),其余两项只有部分中间产物。Wikidata 权威 ID 与文献著录 [S] 条目核验**转入下轮**;其已完成部分的可用产物经复核后才可入库。

### 本轮之后仍待办(更新)

- [ ] 人工复核轮次 1 的 12 项处置(逐项签认或驳回)
- [ ] 读 SRC-000033 正文,核实检索摘要三项细节并登记页码
- [ ] CLM-000109:完整核实(Kjellberg 货舱表、Warwick 拍卖目录、商馆档案、中文学术文献)
- [ ] 反向证据检索(逐条主张)并填写 `contradiction_notes`
- [ ] Wikidata 权威 ID(机构 25、地点 8;代理运行中断,产物仅部分)
- [ ] 文献综述 [S] 条目著录核验(代理运行中断,部分 CNKI/Crossref 产物在仓库外待复核)
- [ ] 以浏览器渲染方式复核脚本壳页面(如需将 SRC-000017 / 000018 用作证据)
- [ ] 核实「颁授典礼」举行情况(会后报道)
- [ ] Carlotta 逐件核对 OBJ-000005 / CLM-000110、NMOK 系列雕塑、Sirén 档案的箱号与权利
