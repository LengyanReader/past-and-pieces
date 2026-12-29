# DB05 · Research Questions & Evidence — 事实主张登记(种子数据)

> 每条主张:claim → 支持来源(SRC + 原文引述)→ 状态 → 证据等级 → 未决问题。
> 状态词表:Verified / Partially Verified / Disputed / Unverified / Rejected(对话 [13] 6.1)。
> **本文件只登记「历史事实主张」;解释、评价、法律主张、规范建议另列(不混入,对话 [13] 10.1)。**
> **核查记录(2026-12-28 如实补注):** 各主张的核实由 agent 于 2026-12-27~28 执行,核查人与日期见 `data-infrastructure/database/seed.yaml` 的 `registry_meta` / `claim_meta`;**人工复核尚未记录**。「相反证据」一栏除 CLM-000001 外均未登记——空白表示**未做反向证据检索**,不等于「无相反证据」。带限定的「Verified(大部分/核心/部分)」按状态机记为 Partially Verified。

## CLM-000001 · Lagrelius 收藏规模约 6,000 件中国化石

| 字段 | 值 |
|---|---|
| claim | The Lagrelius collection contains ~6000 Chinese fossils comprising Pleistocene and Neogene mammals from ~1 to 9 million years ago, and Cretaceous dinosaurs, turtles and fish from 73 to 140 million years ago. |
| 关联实体 | COL-(Lagrelius 收藏,待建)· INS-(Museum of Evolution)· PLC-(Uppsala) |
| 支持证据 | SRC-000001「The Lagrelius collection contains ~6000 Chinese fossils comprising Pleistocene and Neogene mammals from ~1 to 9 million years ago, and Cretaceous dinosaurs, turtles and fish from 73 to 140 million years ago.」(IUGS,原文引述同左)· SRC-000002「Among the thousands of fossils in the Lagrelius Collection is the famous Hipparion fauna, large mammals reminiscent of those found on the savannas of the Serengeti today.」/SRC-000003「The Lagrelius Collection contains thousands of fossils.」(UU:thousands of fossils) |
| 状态 | **Verified**(机构资料互证:E3;两独立机构表述一致) |
| 相反证据 | 无 |
| 未决问题 | 具体件数「约 6,000」的构成清单(哺乳类/恐龙等分项)待馆方收藏数据库核实;集合证据≠单件证据 |

## CLM-000002 · 1918–1923 年 800+ 箱化石运抵乌普萨拉

| 字段 | 值 |
|---|---|
| claim | Between 1918-1923 more than 800 crates of fossils were shipped to Uppsala for study. |
| 关联实体 | EVT-(运输事件,待建)· COL-(Lagrelius)· INS-(Museum of Evolution) |
| 支持证据 | SRC-000001「Between 1918-1923 more than 800 crates of fossils were shipped to Uppsala for study.」(IUGS,原文同左)· SRC-000003(UU 2026-12-14:「Between 1918 and 1923, more than 800 crates of fossils were shipped from China to the Museum of Evolution in Uppsala as part of a cooperation agreement between the Chinese and Swedish governments.」) |
| 状态 | **Verified**(E3,两机构一致) |
| 未决问题 | 各批次(每箱)的具体时间与清单——原始运输记录待寻(对话 [11] 已列为待办);「协议原文、适用范围和执行记录」待查 |

## CLM-000003 · 中国以外最大的中国脊椎动物化石收藏(受双边政府协议约束)

| 字段 | 值 |
|---|---|
| claim | It is today the largest collection of Chinese fossil vertebrates held outside of China under a permanent bilateral government agreement. |
| 关联实体 | COL-(Lagrelius)· EVT-(政府协议,待建)· INS-(中国地质调查所 / UU) |
| 支持证据 | SRC-000001「It is today the largest collection of Chinese fossil vertebrates held outside of China under a permanent bilateral government agreement.」(IUGS,原文同左)· SRC-000003(UU:「Today, the collection of Chinese vertebrate fossils is the largest outside China.」)· SRC-000002(UU:「the largest collection of fossil Chinese vertebrates outside of China, based on a mutually binding agreement」) |
| 状态 | **Verified**(E3,三方一致) |
| 未决问题 | 协议文本原件与条款细节(E1 级证据待寻);「permanent」的法律性质待法律文件核实 |

## CLM-000004 · 2026 年 IUGS 认定为 Global Geological Heritage Collection(北欧唯一)

| 字段 | 值 |
|---|---|
| claim | IUGS 于 2026 年将 Lagrelius 收藏认定为 Global Geological Heritage Collection;为北欧地区唯一;据 UU 2026-11-03 报道,正式颁授典礼定于 2026-11-04–08 在葡萄牙 Algarvensis Geopark 举行(预告;会后报道未检索)。 |
| 关联实体 | COL-(Lagrelius)· INS-(IUGS)· PER-(Jan Ove R. Ebbestad) |
| 支持证据 | SRC-000001「Geo-collections Lagrelius Collection Sweden…The Lagrelius collection: the largest Chinese fossil vertebrate collection held outside of China from the pioneering age of scientific discoveries.」(IUGS 登记页)· SRC-000002(UU 2026-11-03:「designated as a global Geological Heritage Collection by the prestigious International Union of Geological Sciences (IUGS)…The only one in the Nordic region」)· SRC-000003「The International Union of Geological Sciences (IUGS) has now designated it a Global Geological Heritage Collection.…It is the Nordic region’s only geological heritage collection」 |
| 状态 | **Verified**(E3/E1:认定机构的登记记录本身即该事实的一手记录) |
| 未决问题 | 认定证书/名单的正式文号;「北欧唯一」仅覆盖现有地质遗产收藏名单;颁授典礼原文为「will attend…taking place November 4–8, 2026」的事前预告,举行情况待会后报道核实(2026-12-29 回源核验时据原文收紧主张措辞) |

## CLM-000005 · 周口店出土的 4 枚北京人牙齿为二战前发掘的唯一现存遗物

| 字段 | 值 |
|---|---|
| claim | 4 枚北京人(Homo erectus pekinensis)牙齿 1921 年由 Otto Zdansky 发现于周口店(约 40 万年前);北京人主收藏二战期间失踪;这 4 枚牙齿是战前发掘的唯一现存遗物;2011 年开封未启箱再发现 1 枚。 |
| 关联实体 | OBJ-(北京人牙齿,待建)· PER-(Otto Zdansky)· PLC-(周口店,UNESCO 世界遗产) |
| 支持证据 | SRC-000003「In 1921, a young man called Otto Zdansky was sent there by Uppsala University’s Department of Palaeontology to work on the excavations. During his first week, he found a tooth that was clearly from a human.…The only existing remnants from the pre-war excavations are the teeth at the Museum of Evolution in Uppsala. It therefore caused quite a stir when unopened crates were unpacked in 2011 and another tooth from Peking Man was found.」(UU 2026-12-14,全文多处)· SRC-000001(IUGS:「The LC have four original teeth of Peking Man. They come from Zhoukoudian, a UNESCO world heritage site, and were discovered in 1921…」引 Sun 2024) |
| 状态 | **Verified**(E3;学术细节另见 Sun 2024 — E2,待读原文) |
| 未决问题 | 2011 年新发现牙齿的发表记录待查;「唯一现存遗物」为机构表述,学界如有争议须登记 Disputed |

## CLM-000006 · 安特生收藏约 55,000 件,占远东文物博物馆馆藏一半以上,为中国以外最大的中国新石器材料收藏

| 字段 | 值 |
|---|---|
| claim | Johan Gunnar Anderssons samling vid Östasiatiska museet är den största av neolitiskt (alltså från yngre stenåldern/bondestenåldern) kinesiskt material utanför Kina. Samlingen utgör därtill drygt hälften av det totala samlingsbeståndet vid Östasiatiska museet, med omkring 55 000 föremål.(瑞典文原文;2026-12-29 回源核验:原登记漏掉括注「(alltså från yngre stenåldern/bondestenåldern)」且未加省略号,已按页面原文补全) |
| 关联实体 | COL-(安特生收藏)· INS-(Östasiatiska museet)· PER-(Johan Gunnar Andersson 安特生) |
| 支持证据 | SRC-000005「Johan Gunnar Anderssons samling vid Östasiatiska museet är den största av neolitiskt (alltså från yngre stenåldern/bondestenåldern) kinesiskt material utanför Kina. Samlingen utgör därtill drygt hälften av det totala samlingsbeståndet vid Östasiatiska museet, med omkring 55 000 föremål.」(VMK 数字化项目页,原文同左) |
| 状态 | **Verified**(E3) |
| 未决问题 | 55,000 件的分类构成(陶片/石器/骨器)待 Carlotta 数据库查询 |

## CLM-000007 · 远东文物博物馆中国收藏约 30,000 件,为馆外最大

| 字段 | 值 |
|---|---|
| claim | I dag är museets Kinasamling den största utanför landet självt(中国收藏为该国以外最大);中国约 30,000 件、日本约 4,500、蒙古约 1,500、印度约 1,160。 |
| 关联实体 | COL-(Kinasamling)· INS-(Östasiatiska museet) |
| 支持证据 | SRC-000004「I dag är museets Kinasamling den största utanför landet självt.…De största samlingarna kommer från Kina med omkring 30 000 föremål, följt av Japan med cirka 4 500, Mongoliet med runt 1 500 och Indien med ungefär 1 160 föremål.」(VMK 收藏页,原文同左) |
| 状态 | **Verified**(E3) |
| 未决问题 | 与 CLM-000003「最大」表述的对象差异(化石收藏 vs 中国收藏整体)——两者不矛盾,但引用时须区分口径 |

## CLM-000008 · 安特生 1920–1924 年在中国发现 50 余处史前遗址;1926 年瑞典部分藏品成为博物馆建馆基础

| 字段 | 值 |
|---|---|
| claim | Johan Gunnar Andersson 1910 年代受聘中国政府从事地质调查;1920–1924 年考古调查;总计发现 50 余处史前遗址,在很大程度上奠定中国考古学基础;出土物在瑞中之间分配,1926 年瑞典部分成为 Östasiatiska samlingarna 基础。 |
| 关联实体 | PER-(安特生)· INS-(中国地质调查所 / Östasiatiska museet)· EVT-(发掘与分配事件) |
| 支持证据 | SRC-000005(「Totalt upptäcktes fler än 50 förhistoriska platser…」)· SRC-000004(「…Johan Gunnar Anderssons arkeologiska undersökningar i Kina 1920–1924…」) |
| 状态 | **Verified**(E3);「奠定中国考古学基础」属机构评价,另作 Scholarly Interpretation 记录 |
| 未决问题 | 七批返还(1927–1936)的批次与数量清单——据学术文献(E2)待查;分配合约文本待寻 |

## CLM-000009 · 瑞典东印度公司数字档案超过 10,000 页

| 字段 | 值 |
|---|---|
| claim | The University Library's archives of the Swedish East India Company consist of handwritten ship's muster rolls, ship's journals, diaries, and other company records. In total, the collection includes more than 10,000 pages of digitized material. |
| 关联实体 | INS-(Gothenburg University Library)· EVT-(东印度公司贸易,1731–1813) |
| 支持证据 | SRC-000007「The University Library’s archives of the Swedish East India Company consist of handwritten ship’s muster rolls, ship’s journals, diaries, and other company records. In total, the collection includes more than 10,000 pages of digitized material.」(平台首页,原文同左) |
| 状态 | **Verified**(E3) |
| 未决问题 | 数据库平台迁移期间(2026 春)的访问状态;具体船只/航次目录待检索录入 |

## CLM-000010 · 乌普萨拉硕士项目:120 学分、哥特兰校区(Visby)、英语授课

| 字段 | 值 |
|---|---|
| claim | Master's Programme in Cultural Heritage and Sustainability:120 credits;Campus Gotland(Visby);English;主修 Conservation;需 1 页 statement of purpose。项目自述定位:探索物质与非物质遗产同可持续性的联系,回答「遗产如何被可持续地保存、使用与发展、并成为区域发展的驱动力」;四大专业化方向:heritage and regional development / heritage in identity politics / heritage and the environment / heritage in peace and conflicts(2026-12-29 补登记,依据同一官方页) |
| 关联实体 | INS-(Uppsala University)· QST-(论文选题衔接,待建) |
| 支持证据 | SRC-000008「The programme is offered at Uppsala University Campus Gotland in Visby.…The programme leads to the degree of Master of Arts (120 credits) with Conservation as the main field of study.…programme-specific statement of purpose (1 page)…Language of instruction English」「What is the role of cultural heritage in a world challenged by globalisation, climate change and social exclusion?…The Master's Programme in Cultural Heritage and Sustainability aims to provide an advanced understanding of how cultural heritage and sustainability are connected. It will help you answer questions on how cultural heritage can be preserved, used and developed in sustainable ways, and how cultural heritage can be used as a driving force for regional development.…They will give you a broad introduction to the field of cultural heritage and sustainability, as well as the possibility to specialise in the following areas: heritage and regional development heritage in identity politics heritage and the environment heritage in peace and conflicts」(项目官方页,原文各处) |
| 状态 | **Verified**(E3) |
| 未决问题 | 2027 秋季入学的具体申请要求以当年招生页为准 |

## 待核实主张(尚未核实的对话转述,按 E5 保留)

| 编号 | 主张(来自对话 [11]) | 状态 | 下一步 |
|---|---|---|---|
| CLM-000011 | 合作涉及翁文灏(Weng Wenhao) | **Verified**(E2,SRC-000032「The fieldwork was planned in collaboration with Ding Wenjiang, Director of China’s National Geological Survey, and his successor Weng Wenhao and was financed by the Swedish China Committee and the Swedish state.」(BMFEA 第 82 卷,2021,主编前言 Eva Myrdal,p.5) 旁证 SRC-000033「履约与权变：安特生、翁文灏在仰韶文化研究中的互动…仰韶文化的发现者安特生，与中国地质调查所的两」 学术文献:CNKI 2024《履约与权变:安特生、翁文灏在仰韶文化研究中的互动》(KAGU202402008)——**题录与摘要首句已读,正文未读**;检索摘要指翁与丁文江共同主持中国地质调查所、与步达生谈判建立新生代研究室(周口店)、与斯文·赫定谈判西北考查团(此三项仍为检索级转述)。**范围注**:机构页面仅列 Andersson 与丁文江系因涉及 1918–1923 化石协议的具体署名。**2026-12-28 复核**:原记 Verified;因来源未读原文,按状态机调整为 Partially Verified。**2026-12-29 回源核验**:题名原登记「履行与权变」系误录——CNKI 题录页(四处)与作者所在学院著作目录(中国社会科学院大学历史学院,UCASS)均作「履约与权变」,已更正;题录摘要仅公开首句(「仰韶文化的发现者安特生，与中国地质调查所的两…」后文截断),题名本身即支持「安特生—翁文灏在仰韶文化研究中的互动」。**2026-12-29 回源核验升级 Partially Verified → Verified**:依据为同行评审出版物(BMFEA 第 82 卷)中的逐字引文;检索摘要三项(共同主持地质调查所、与步达生谈判、与赫定谈判)仍为转述级,未纳入本条主张) | 读 SRC-000033 原文以核实三项细节并登记页码引文;协议原文(E1)仍待寻 |
| CLM-000012 | 乌普萨拉大学 2024 年资料提及与 IVPP 的合作、共同指导博士生及标本三维扫描;收藏保护面临基础设施挑战 | **Verified**(E3,SRC-000021「When we visit the Museum of Evolution, Qin-Qin Shi is deep in the process of 3D-scanning the skull of a gazelle.…The Museum of Evolution is also expanding collaborations with IVPP by hosting a co-supervised doctoral student in 2025 to reconstruct the evolution of fossil giraffes.…A major challenge for the Museum of Evolution is the conservation of these scientifically significant fossil collections」 UU 新闻 2024-10-31:IVPP 研究者 Qin-Qin Shi 3D 扫描羚羊头骨、Danhui Sun 拍摄 100+ 标本;馆藏约 20,000 件中国标本(数百物种);2025 年与 IVPP 联合培养博士生(化石长颈鹿演化);西北大学(西安)博士后 Li Yangfan(九个月访学,中文名待核)的中瑞联合项目获 CSC 资助(**2026-12-29 回源核验更正**:原文「His Chinese-Swedish joint-project is funded by the China Scholarship Council」的 His 指 Li Yangfan,原登记误系于 Benjamin Kear)。**注意口径差异**:UU 称约 20,000 件标本 vs IUGS 称约 6,000 件化石——计数口径待查。「保护基础设施挑战」由瑞典文版 SRC-000027「På museet finns cirka 20 000 exemplar från Kina som omfattar flera hundra arter.…Vi är i desperat behov av infrastrukturellt stöd och strävar efter att öka medvetenheten genom våra nya spännande samarbeten med kinesiska partnerinstitutioner.」 核实,见 CLM-000028;2026-12-28 复核更新本行,至此全部核实) | 口径差异(20,000 vs 6,000)待直接问询馆方 |
| CLM-000013 | 远东文物博物馆档案含收藏形成背景、物品来源与早期考察记录,部分可预约访问 | **Verified(档案内容部分)**(E2,SRC-000019「The MFEA holds extensive image and document-based archives related to Andersson’s work. We identified documents containing information on Andersson and his team’s fieldwork, the people involved and negotiations regarding splitting the collections between the MFEA and Chinese partners.…123 complete ceramic vessels and 87 boxes of archival records with thousands of pages.」:87 箱档案含田野/个人日记、信件、物品与运输清单、遗址地图及**与中方分配收藏的谈判文件**)。「部分可预约访问」仍 Unverified | 馆方档案访问政策待直接问询 |

## 清单项目线索([1]/[3] 恢复内容,全部 E5 待核实)

> 2026-12-27 由用户提供的原始对话(chatt1.md)恢复;以下为 ChatGPT 表述的事实细节,**未独立核实**,按 E5 登记,随机构目录逐一核实后升级。

| 编号 | 线索 | 出处 | 待核实点 |
|---|---|---|---|
| CLM-000101 | 卓宁霍姆宫中国宫(Kina Slott)始建于 1753 年,为王后 Lovisa Ulrika 的生日礼物(Adolf Fredrik 赠);原建筑 1763 年因腐朽拆除,按 Adelcrantz 设计重建;欧洲中国风(Chinoiserie)实物见证 | [1] | **Verified**(E3,SRC-000022 王室官网历史页:「The original building was demolished in 1763, as it had been attacked by 'fungus', and was replaced by a new one designed by architect Carl Fredrik Adelcrantz.」;1753-07-24 赠礼细节同页) |
| CLM-000102 | Gripsholm 餐具组(中国外销瓷,瑞典东印度公司董事赠国王 Gustav III;1776 年随 Terra Nova 号抵哥德堡) | [1] | **Verified**(E3:SRC-000025 Nationalmuseum 藏品库「Kopp med fat ur Gripsholmsservisen」等条目;存世件分藏 Nationalmuseum/远东文物博物馆/王室 Husgerådskammaren。700+ 件原规模、1819 年拍卖、Karl XV 回购等历史细节来自学术文献,待读原文后再登记细节) |
| CLM-000103 | Röhsska 博物馆藏有中国工艺品/古代陶器收藏 | [1] | **Verified**(E3,SRC-000026 馆方展介:「Museets kinesiska samling är en av de äldsta museisamlingarna i Europa med stort kulturhistoriskt värde. Det äldsta föremålet är Banshan-keramiken, gravkärl från 2500 år f.Kr.」;收藏基础为 1900 年代初 Thorild Wulff 率队的中国采集之旅;「约 1,400 件」规模数字待馆方目录确认,暂不登记) |
| CLM-000104 | Sven Hedin 考察及民族志收藏存于瑞典民族志博物馆(最大宗来自 1927–35 中瑞西北科学考查团,入藏号 1935.50) | [3] A04 | **Verified**(E3,SRC-000023 Sven Hedin Foundation:「The by far largest collection is the one built during the last expedition (1927-35)…Today it is given an accession-number of the Ethnographic Museum (1935.50)」;1927–35 考古材料按协议于 1950 年代初分批归还中国,今存北京中国国家博物馆(前中国历史博物馆),同页) |
| CLM-000105 | Osvald Sirén 中国摄影及研究档案存于瑞典机构 | [3] A05 | **Verified**(E3,SRC-000024「Påsikt i Osvald Siréns arkivmaterial, 110353-110430 ("box 122").…Statens museer för världskultur - Östasiatiska museet」:远东文物博物馆 Bildarkiv 的 kulturarvsdata.se RDF 记录 10837794(Bildarkivnummer 110357)证实 Sirén 档案材料按箱编目——该记录为「box 122」;原登记「134–138 号箱」为 2026-12-27 检索所见,本次复核未能复现,保留为待核;原链接 `https://kulturarvsdata.se/SMVK-OM/Bildarkiv/` 于 2026-12-29 返回 404,已改指该活记录(HTML/Carlotta 版为脚本壳,无法以纯 HTTP 复核)· SRC-000034「Utöver detta kan särskilt nämnas ett tidigare okänt fotoalbum, med bilder från Osvald Siréns resor till Japan och Kina 1929–1930.…Den externa digitaliseringen har berört arkivmaterial från Osvald Sirén och omfattar arkivhandlingar, främst originalmanus till Siréns publikationer.」(SMVK 2023 年年报 p.38:Sirén 1929–1930 年日本/中国之行照片册,及其著作原始手稿等档案的数字化)。**权利**:记录 10837794 标注 mediaLicense CC0、「Utgången upphovsrätt」(版权已过期);原登记「部分影像 CC BY-NC-ND」本次未能复现——权利按件而异,使用前须逐件核对。**未核实细节**:Sirén 1918–1935 年间四次赴中国/日本(文献转述);书信等文书(年报仅证实「著作原始手稿」)) |
| CLM-000106 | 瑞典钢铁、金属工业与中国近代工业化存在历史关联 | [1] 四 | **Unverified**(E5;2026-12-28 复核仍未核实)。E 类已有首个核实锚点(CLM-000024 瑞典火柴,E1),但本条(钢铁/金属工业)尚无来源 |
| CLM-000107 | 瑞典东印度公司存续于 1731–1813 年,垄断对华贸易,进口茶叶、丝绸与瓷器 | [1]/[3] | **Verified**(E3,SRC-000007 平台原文:「The Swedish East India Company was active between 1731 and 1813. It held a monopoly on trade with China and imported, among other goods, tea, silk, and porcelain.」);具体航次/商品目录仍待录入 |
| CLM-000108 | 仰韶遗址、周口店遗址与瑞典考古学家的关联(安特生/Zdansky) | [1] 二 | **Verified**(E3:SRC-000005「Johan Gunnar Andersson anställdes av den kinesiska staten under 1910-talet, med uppdraget att utföra geologiska undersökningar i Kina. Projektet skulle komma att växa till att även inbegripa omfattande arkeologiska utgrävningar under 1920-talet. Totalt upptäcktes fler än 50 förhistoriska platser, vilket till stor del kom att lägga grunden för den arkeologiska vetenskapen i Kina.」 安特生 1920 年代考古调查、50+ 史前遗址(页面未点名仰韶);SRC-000003「In 1921, a young man called Otto Zdansky was sent there by Uppsala University’s Department of Palaeontology to work on the excavations.…Palaeontologist Otto Zdansky led the fieldwork in China, and the fossils were shipped to Uppsala for scientific description.」 周口店 1921 年 Zdansky 发现北京人牙齿;SRC-000032「In 2021 it is one hundred years since Johan Gunnar Andersson and his Chinese colleagues excavated a Neolithic settlement site in Yangshao, Henan Province, and a Palaeolithic cave site in Zhoukoudian, Beijing Municipality.…100th Anniversary of the Discovery of the Yangshao Culture by Johan Gunnar Andersson (1874–1960)」(BMFEA 第 82 卷,2021,仰韶文化发现百年纪念专号,封面题名;E2) 安特生与仰韶文化关联的直接学术来源。**2026-12-29 回源核验**:原记「1920–1924 调查」「含仰韶」不在 SRC-000005 页面文字中,已按原文改写并补挂 SRC-000032) |
| CLM-000109 | 瑞典东印度公司对华贸易以茶叶、丝绸与瓷器为主,不涉及鸦片贸易(方向五 THS-5 的敏感性**保护性前提**) | `docs/RISK-ASSESSMENT.md` §3(2026-12-28 补登;2026-12-29 定向检索后更新) | **Unverified(分项说明)**。(a)「贸易以茶、丝、瓷为主」:SRC-000007 原文「imported, among other goods, tea, silk, and porcelain」(E3),「为主」超出原文强度,需 Kjellberg 货舱表或拍卖目录(E1)支撑;(b)「不涉及鸦片」:2026-12-29 定向检索 SRC-000036「"opium" nämns i följande dokument: Relation beträffande handeln på Batavia, Isle de France och Kanton (p. 2)」——数字化档案主题索引中 opium 词条仅一处,唯一关联文档 H 22:9(巴达维亚/毛里求斯/广州贸易报告,19 世纪初)的 p.2 主题标签为荷兰东印度公司/孟加拉/巴达维亚语境;索引未见瑞典航次鸦片记载,但**索引覆盖不全**(私商渠道、未数字化部分、1786–1813 年特许期),「无记载」≠「未涉」。(b) 核实前,前提不得写入论文;Kjellberg *Svenska ostindiska compagnierna*、Warwick 数字化拍卖目录(1733–1759,E1)、广州商馆档案与中文学术文献均待查 |

## 论文方向登记(D04 种子,[3] 四)

> 六个方向均为「候选」而非已定题;选题须过对话 [9] 的七项评估(学术价值、一手材料、导师、实习、时间、博士延伸、可留存成果)。

| 方向 | 核心问题 | 依托机构/材料 | 状态 |
|---|---|---|---|
| THS-1 安特生收藏:来源、数字化与跨国遗产管理 | 来源研究 + 数字化 + 归属 | Östasiatiska museet(Carlotta 数据库、Antiquity 2026 研究项目) | 候选 |
| THS-2 Lagrelius 收藏:可持续保护与数字遗产 | 自然科学标本是否纳入跨国文化遗产治理 | Museum of Evolution / IVPP | 候选 |
| THS-3 Röhsska 中国收藏:来源研究与博物馆伦理 | Provenance + 博物馆伦理 | Röhsska Museum | 候选 |
| THS-4 卓宁霍姆中国宫:再创造 | 中国物质文化在瑞典的再诠释;保护与真实来源呈现 | Drottningholm / 王室收藏 | 候选 |
| THS-5 东印度公司与中国外销瓷:全球贸易 | 贸易网络 → 物质文化遗产 | Gothenburg University Library 档案 | 候选 |
| THS-6 中瑞博物馆数字化与 AI 辅助保护 | 数字化在什么条件下真正改善藏品管理/来源透明/知识共享 | 多机构 | 候选 |

### 敏感性筛查(2026-12-28 · 依用户指令「确保研究方向不触碰敏感话题」;评估依据 `docs/RISK-ASSESSMENT.md`)

> **准入规则:**
> 1. 敏感性 = **低** → 可登记为论文主方向或子课题。
> 2. 敏感性 = **中** → 只能作为低级主方向之下的**限定子课题**,且须同时满足该行的范围限制。
> 3. 敏感性 = **中高 / 高** → **不纳入**论文方向;仅保留登记区中的事实记录。
> 4. 任何方向登记为 THS 之前先在本表定级;未定级者不得进入 `docs/THESIS-DIRECTIONS.md` 的推荐位。
> 5. 「低」级方向若依赖**保护性前提**(如贸易品范围),前提的主张状态未达 Verified 前,不得写入论文论证。
>
> 本表为 v0.2 提案稿:等级沿用 RISK-ASSESSMENT 已评的 11 项,其余 5 项(C、D、F、G、H)为本次补评;放宽或收紧任一行须由用户决定并记入 `.harness/decisions.md`。

| 方向 | 敏感性 | 准入 | 范围限制 | 依据 |
|---|---|---|---|---|
| THS-1 安特生收藏:来源与数字化 | 中 | 限定子课题 | 档案重建与数字化方法;描述性语言;不对历史人物作道德评价 | RISK-ASSESSMENT §4.2 |
| THS-2 Lagrelius 收藏:可持续保护与数字遗产 | 低 | 可作主方向 | 只述协议与事实;聚焦保存状况、藏品管理与长期保存 | RISK-ASSESSMENT §4.1 |
| THS-3 Röhsska 中国收藏:来源研究 | 中 | 限定子课题 | 只做馆藏档案与来源记录研究 | RISK-ASSESSMENT §4.2 |
| THS-4 卓宁霍姆中国宫:再创造 | 低 | 可作主方向 | 建筑与保护史;不做意识形态解读 | RISK-ASSESSMENT §3 |
| THS-5 东印度公司与中国外销瓷 | 低 | 可作主方向(前提待核) | 限茶、丝、瓷与外销瓷;保护性前提见 CLM-000109(未核实前不得写入论文) | RISK-ASSESSMENT §3 |
| THS-6 数字化与 AI 辅助保护 | 低 | 可作主方向或方法 | 遵守馆方图像与数据使用条款 | RISK-ASSESSMENT §3 |
| THS-7 跨国协议治理比较(原候选 A) | 高 | 不纳入 | 仅作登记区事实记录;不作论文问题或立场议题 | RISK-ASSESSMENT §4.3 |
| THS-8 瑞典火柴工业遗产(原候选 B) | 中 | 限定子课题 | 经济史与工业技术面;不使用战时卷宗的政治背景 | RISK-ASSESSMENT §4.4 |
| THS-9 《中国古生物志》与科学出版网络(原候选 C) | 低 | 可作子课题 | 科学史与出版史 | 2026-12-28 补评 |
| THS-10 Gripsholm 餐具组对象传记(原候选 D) | 低 | 可作子课题 | 器物材料、工艺与保护 | 2026-12-28 补评 |
| THS-11 仰韶—安特生对证(原候选 E) | 中 | 限定子课题 | 以双方文献为准;不作「谁奠基」的排他性断言 | RISK-ASSESSMENT §3 |
| THS-12 周口店与科学记忆(原候选 F) | 中 | 限定子课题 | 一律用 *Homo erectus pekinensis* 学术名;不展开战时遗失的责任叙述 | 2026-12-28 补评(RISK-ASSESSMENT §3 附注) |
| THS-13 当代中瑞合作的观察(原候选 G) | 中 | 限定子课题 | 只述公开报道的合作事实;不评述机构关系;在世人物只用公开资料 | 2026-12-28 补评(RISK-ASSESSMENT §4.7) |
| THS-14 瑞典三馆可持续管理比较(原候选 H) | 低 | 可作子课题 | 限瑞典境内机构之间;不构成两国制度比较 | 2026-12-28 补评 |
| THS-15 宗教艺术遗产:佛教雕塑 / 道教图像(原候选 I) | 中 | 限定子课题 | 图像志、材质、入藏史;不评教义;族群称谓用学术通称 | RISK-ASSESSMENT §4.5 |
| THS-16 赫定收藏线 | 中高 | 不纳入 | 只作登记区数据(收藏与考察史);不作论文方向、不涉其人 | RISK-ASSESSMENT §4.6 |

## 研究问题登记(种子)

| QST 编号 | 问题 | 来源 |
|---|---|---|
| QST-000001 | 中方参与者在 1918–1923 合作规划、野外工作与科学解释中各自承担什么角色?(对话 [11]) | 对话 [11] |
| QST-000002 | 各批次标本的采集地点、编号与运输日期的对应关系?(对话 [11]、CLM-000002) | 对话 [11] |
| QST-000003 | 1918–1923 合作协议的原文、适用范围与执行记录?(对话 [11]) | 对话 [11] |
| QST-000004 | 中国现存相关标本、档案与瑞典收藏能否对应?(对话 [11]) | 对话 [11] |
| QST-000005 | 远东文物博物馆收藏的逐件来源调查(对话 [11] 待办)如何以馆方数据库与档案推进? | 对话 [11] + SRC-000004/000005 |

## 深化轮新增主张(2026-12-27)

| 编号 | 主张 | 状态与证据 |
|---|---|---|
| CLM-000014 | Röhsska 馆藏约 50,000 件设计/工艺/时尚类物品,其中 >10,000 件可在线检索 | **Verified**(E3,SRC-000020:「The Röhsska Museum's collection comprises some 50 000 objects from the fields of design, craft, and fashion.」) |
| CLM-000015 | 「Excavating Andersson」项目截至 2025-05:盘点 680 箱材料(67 个出土地点)、123 件完整陶器、87 箱档案(数千页);已完整重建 3 个遗址的发掘信息 | **Verified**(E2,SRC-000019「By May 2025, we completed a general inventory of 680 boxes of material (ceramic sherds, stone tools, animal bones, small finds) from 67 find locations, 123 complete ceramic vessels and 87 boxes of archival records with thousands of pages.…We have fully reconstructed excavation information for three sites」 摘要原文) |
| CLM-000016 | 许多遗址由白万玉(原为厨师与马夫)发现,他直接参与考古工作;中方成员贡献正在被识别 | **Verified**(E2,SRC-000019:「many sites were discovered by Bai Wanyu. Originally employed as cook and groom…」) |
| CLM-000017 | 安特生收藏档案含与中方分配收藏的谈判文件(日记、信件、物品与运输清单、遗址地图等) | **Verified**(E2,SRC-000019:「documents containing information on…negotiations regarding splitting the collections between the MFEA and Chinese partners」) |
| CLM-000018 | Antiquity 项目获中国国家社科基金(23AH018)与河南省研究支持计划(2025-CXTD-03)资助 | **Verified**(E2,SRC-000019「This research was supported by the John Fell Research Fund (EBD00020Ö and EBD00460), US National Science Foundation (231673), Jackie Lambert Research Fund, Meyerstein Foundation, American Philosophical Society, Wesleyan University and Furman University, National Social Science Fund of China (23AH018), Henan Province Research Support Program (2025-CXTD-03).」 致谢栏) |

## 验证轮 2 新增主张(2026-12-27 晚)

| 编号 | 主张 | 状态与证据 |
|---|---|---|
| CLM-000019 | 1927–1935 年 Sven Hedin 末次考察即「中瑞西北科学考查团」(the Sino-Swedish Expedition);其民族志收藏为民族志博物馆 Hedin 收藏的最大宗(入藏号 1935.50) | **Verified**(E3,SRC-000023「Archaeological collections excavated or collected during Sven Hedin’s last expedition to Chinese Central Asia (1927-1935), “the Sino-Swedish Expedition”, were however managed differently, in accordance with the agreement governing such finds.…The by far largest collection is the one built during the last expedition (1927-35), in various ways augmented afterwards. It constituted what was called the “Hedin-Bendix Collection” and later the “Sven Hedin Foundation Collection”. Today it is given an accession-number of the Ethnographic Museum (1935.50)」)。**2026-12-29 回源核验**:原主张中「为多学科跨国科学考察」为概括性表述,登记来源未直接支持,已移出主张正文;如需保留须另补来源(考查团史研究) |
| CLM-000020 | 1927–1935 考查团的考古材料依协议于 1950 年代初分批归还中国,今存北京中国国家博物馆;新石器时代出土物获准留在瑞典 | **Verified**(E3,SRC-000023:「They were allowed to be brought for analysis and publication to Sweden, but were then to be repatriated to China. This indeed took place in a number of consignments packed and dispatched in the beginning of the 1950:ies.」) |
| CLM-000021 | 《中国古生物志》(Palaeontologia Sinica)1922 年创刊,为中国第一种国际知名科学期刊;由瑞典资助(含 Ivar Kreuger 5 万克朗、安特生捐出约 10 万克朗薪金),成果须发表于中国地质调查所出版物 | **Extracted**(E2 来源已定位:科学通报类中文期刊论文(sciengine 18485FE7…);待读原文后升级) |
| CLM-000022 | 远东文物博物馆中国收藏中,安特生收藏的数字化(2025 年秋)与 Antiquity 项目的盘点(680 箱等)构成当前来源研究的基础 | **Verified**(E3 SRC-000005「Under projektets gång hanterades strax över 30 000 enskilda föremål.」 + E2 SRC-000019「By May 2025, we completed a general inventory of 680 boxes of material (ceramic sherds, stone tools, animal bones, small finds) from 67 find locations, 123 complete ceramic vessels and 87 boxes of archival records with thousands of pages.」) |
| CLM-000023 | 西北考查团期间 Folke Bergman 在额济纳河发现的汉简未获准运往瑞典,辗转后存台北中央研究院 | **Verified**(E3,SRC-000023「The substantial find of wooden slips in Chinese, from the Han-dynasty, made by Folke Bergman in Edsin Gol/Edsina during the Sino-Swedish Expedition was, however, not allowed to be moved to Sweden.…It was evacuated to Nanjing from Beijing and then to Washington, from where it was repatriated to China, but in that case to Taiwan, where this important collection from the Han dynasty today is found with the Chinese Academy of Science in Taipei.」) |

## 验证轮 3 新增/升级主张(2026-12-27 深夜)

| 编号 | 主张 | 状态与证据 |
|---|---|---|
| CLM-000024 | 瑞典火柴公司(Svenska Tändsticks AB)自 1915 年涉足中国火柴贸易;上海代表设立瑞中洋行(Swedish-Chinese Export & Import Co.)与 Cathay Match Co.;1928-09 收购上海日资燧生(Suisung)厂并以瑞典机器重建;1931-12 改组为 American–Far Eastern Match Co. | **Verified**(**E1**,SRC-000029「Thus this company since the year 1915 has also been greatly interested in the match trade in China.…These interests were originally taken care of by a representative of the Swedish Match Co. in Shanghai, who later on established the Swedish-Chinese Export and Import Co. and also the Cathay Match Co. both of which were purely Swedish concerns.…In September 1928 the Swedish Match Co. purchased a factory, which at that time was owned by a Japanese firm in Shanghai, the Suisung Co.…Subsequently in December 1931 a new company, the American – Far Eastern Match Co., was formed, taking over the said Shanghai factory.」 JACAR 档案内瑞典公使馆备忘录原文,1941-12-19。**2026-12-29 回源核验**:JACAR 目录用页内嵌备忘录 OCR 文本,上述三处细节逐字复现;OCR 将 Tändsticks 作「Tandsticks」,引用以影像为准;案卷标题含战时用语「在支」「敵性」,引用须保留原文并加注——见 `docs/RISK-ASSESSMENT.md`) |
| CLM-000025 | 瑞典火柴输华 1920 年约 2,500 箱(占进口 1.5%)→1923 年 8,020 箱(18%);1930 年进口值逾 101 万海关两 | **Extracted**(E2 学术文献已定位:日本社会经济史期刊 jstage + CNKI 学位论文;数字据检索摘要登记,待读原文) |
| CLM-000026 | 中国民族火柴业以关税保护(1931 年火柴进口关税升至 40%)与中瑞日联营社应对瑞典倾销;刘鸿生为代表性人物 | **Extracted**(E2 文献已定位:CNKI 2022 江西师大硕士论文、2024《兰台世界》;待读原文) |
| CLM-000027 | 河南省文物考古研究院成立于 1952 年 6 月(前身河南省文化局文物工作队;1981 更名文物研究所;1994 文物考古研究所;2012 现名) | **Verified**(E3,SRC-000028「河南省文物考古研究院成立于1952年6月，其前身为河南省文化局文物工作队，1981年2月改名为河南省文物研究所，1994年12月更名为文物考古研究所，2012年10月更名为河南省文物考古研究院。」) |
| CLM-000028 | 进化博物馆保护挑战:Benjamin Kear(策展人/研究者)公开表示「desperat behov av infrastrukturellt stöd」(亟需基础设施支持) | **Verified**(E3,SRC-000027「En stor utmaning för Evolutionsmuseet är att bevara dessa vetenskapligt betydelsefulla fossilsamlingar", säger Benjamin Kear, intendent och forskare vid Evolutionsmuseet.…Vi är i desperat behov av infrastrukturellt stöd och strävar efter att öka medvetenheten genom våra nya spännande samarbeten med kinesiska partnerinstitutioner.」 瑞典文版原文引述)——**CLM-000012 至此全部核实** |

## 宗教维度(佛教/道教)主张(2026-12-27 深夜)

| 编号 | 主张 | 状态与证据 |
|---|---|---|
| CLM-000029 | 远东文物博物馆藏有以中国佛教雕塑为主体的代表性雕塑收藏,主要由 Osvald Sirén 征集;1929–30 年第三次东亚之行购入约 30 件重要雕塑;馆藏含隋代佛像(编号 100928)、隋白大理石佛像(NMOK-014)、唐砂岩释迦坐像(NMOK-020)、北魏贴金彩绘菩萨像(NMOK-495,Sirén 1952 年捐赠)等 | **Verified(核心)**(E3:SRC-000030「Den här kinesiska Buddhaskulpturen saknar huvud och händer och är tillverkad i Kina under Sui-perioden som varade mellan år 589 och 618 e.v.t.…Förvärvad i Peking av Osvald Sirén…Sui perioden (581-618). Från Ting chou eller närliggande trakt. Vit kristallisk marmor.」 隋佛像记录原文;NMOK 系列为检索级,待逐件在 Carlotta 核);E2:Sirén 1925 年四卷本 *Chinese Sculpture from the 5th to the 14th Century* 为西方首部系统研究;Törmä 2013 *Enchanted by Lohans*(HKU Press)待读 |
| CLM-000030 | 世界文化博物馆(哥德堡)藏瑶族(Iu Mien)道教仪式画两幅主神像,约 1880 年绘于老挝北部,画师为中国籍;1964/1967 年由 Peter K. 于泰国清莱 Mae Chan 征集 | **Verified**(E3,SRC-000031「Rituell Målning cm x: 43 cm, Yao-taoistisk. en av de. två toppfigurerna…omkring:.-1880-av-kine-sisk-specialist…Insaml~ av: . Peter K.」 档案卡原文;细节据检索摘要补充,标注) |
| CLM-000031 | 道教相关文物散见瑞典多馆:ÖM 道教坐像(NM-1897-0234,1897 年 Holmström 捐赠);Nationalmuseum 五幅道教题材绘画(N.M.O.K. 323–327)、Sirén 经手的道教宗师肖像、13 世纪或更早《二道士与酒器》(N.M.O.K. 381);Hallwylska 吕洞宾像与麻姑瓷器;Kulturen(Lund)明代道教众神画;瑞典皇家图书馆 KB Kines10 儒道圣贤画像册(44 幅手绘) | **Extracted**(E5 检索级多馆线索,各件待逐项核实后升级) |
| CLM-000032 | 赫定收藏的佛教相关内容:考查团购集中文、蒙古文、藏文书籍、版刻与写本,并含「ethnographic/Buddhist collections」;1933–34 芝加哥与 1939 纽约展出的「Golden Temple」复制殿即出自 Chengde/Jehol 原寺,部分物件经 Jacques Marchais Museum 流转,殿与相关收藏 1957 年转 Harvard Yenching Institute(1962 年由该院提出无偿归还 Sven Hedin Foundation) | **Verified**(E3,SRC-000023「It constituted the furnishing of the “Golden Temple” exhibited there, a copy of the original temple found in Chengde/Jehol, financed by Vincent Bendix, arranged for by Sven Hedin…again on display with the “Golden Temple” in New York (during the World Exhibition there in 1939)…During the Sino-Swedish expedition books, block-prints and manuscripts in Chinese, Mongolian and Tibetan were acquired by the Sino-Swedish Expedition.…in 1957 again transferred, this time to the Harvard Yenching Institute」 基金会页原文)。**2026-12-29 回源核验**:原主张中「铜鎏金文殊菩萨像、唐卡、佛像等,以呈现藏传佛教为目的」在登记来源与全部已抓取来源中均无记载,属对话 [3] 的 E5 表述,已拆出为 CLM-000110;本条措辞按原文收紧 |
| CLM-000110 | 赫定收藏含铜鎏金文殊菩萨像、唐卡、佛像等,以呈现藏传佛教为目的 | **Unverified**(E5:出处为对话 [3] 的 ChatGPT 表述;2026-12-29 回源核验时自 CLM-000032 拆出——登记来源 SRC-000023 未见具体物件记载;待在 Carlotta / 民族志博物馆目录逐件核实后方可入库,seed 中 OBJ-000005 同步降级) |

### 研究问题新增

| QST-000006 | 当代瑞典是否存在有组织的道教团体/实践网络?其与中国的关联如何?(初步检索未见瑞典道教协会——这一「缺席」本身值得研究) | open |
| QST-000007 | 瑶族道教仪式画(1967.07.0010–0011)的当代归属与数字公开程度;能否纳入中瑞(及瑶族)三方遗产叙事? | open |

## UU 项目全览主张(2026-12-29 新增)

> 依用户指令「把和 UU 项目相关的所有内容囊括进去:课程、老师、学者、研究、定位、影响、延伸」。以下均为 2026-12-29 直接从官方页面族逐字核验后登记;后续深读(katalog 教师名录、各课程大纲、博士手册 PDF)可继续扩充。

| 编号 | 主张 | 状态与证据 |
|---|---|---|
| CLM-000111 | 项目结构:两年 120 学分;必修课 15 学分 + 选修 60 学分 + 论文 45 学分;第二、三学期选修可作实习或国际交换;第一年修完可先获 60 学分一年制硕士学位 | **Verified**(E3,SRC-000037「The programme comprises two years. The first year of studies can lead to a one-year Master's degree. The second year of studies leads to a two-year Master's degree. It is possible to complement a previous one-year Master's degree in order to obtain a two-years Master's degree.…The programme includes compulsory courses (15 credits), elective courses (60 credits) and a thesis of 45 credits. During semesters two and three, the elective courses offer the opportunity to do an internship or participate in an international student exchange through the University's and the department's exchange agreements.」 教学大纲「Layout of the programme」;学位表述「A one-year or two-year Master's degree (60 or 120 credits respectively) in conservation」) |
| CLM-000112 | 课程清单:第一学期 Introduction to Heritage and Sustainability 7.5 + Theories and Methods in Heritage and Sustainability 7.5 + Master's Thesis in Conservation(45 学分中的 15,论文自第一学期启动);第二、三学期选修:Heritage Politics and Identity 7.5 / Cultural Heritage in Peace and Conflict 7.5 / Cultural Heritage as a Driver for Regional Development 7.5 / Heritage and the Environment 7.5 / Specialised Course in Conservation 15 / Internship in Conservation 15 或 30;第四学期 Master's Thesis in Conservation(其余 30) | **Verified**(E3,SRC-000008「Introduction to Heritage and Sustainability, 7.5 credits Theories and Methods in Heritage and Sustainability, 7.5 credits Master's Thesis in Conservation, 15 of 45 credits Semesters 2 and 3 Heritage Politics and Identity, 7.5 credits Cultural Heritage in Peace and Conflict, 7.5 credits Cultural Heritage as a Driver for Regional Development, 7.5 credits Heritage and the Environment, 7.5 credits Specialised Course in Conservation, 15 credits Internship in Conservation, 15 or 30 credits Semester 4 Master's Thesis in Conservation, 30 of 45 credits」 项目页「Courses within the programme」) |
| CLM-000113 | 项目目标含「获得保护学博士学习(doctoral studies in conservation)的先修条件」与「具备遗产领域高级专业工作的能力」;目标还含独立完成小型研究任务、批判方法与深度知识 | **Verified**(E3,SRC-000037「acquire the prerequisites for admission to doctoral studies in conservation…be equipped for advanced professional tasks in the heritage sector.」 教学大纲「Aims」;硕博贯通的官方依据即此句) |
| CLM-000114 | 项目协调员为 Mattias Legnér(官方联系邮箱公开于项目页;其本人为保护学研究者,2023–2024 年在 IJHS / International Journal of Cultural Property / The Historic Environment / In Situ 等有发表,见 SRC-000043 页出版物列表) | **Verified**(E3,SRC-000008「For programme-specific information, please contact Programme Coordinator Mattias Legnér: mattias.legner@uu.se」 联系块;发表信息见 SRC-000043) |
| CLM-000115 | 学院设于两个校区:Uppsala Engelska parken 与 Visby Campus Gotland;部分课程两校区视频连授 | **Verified**(E3,SRC-000038「The Department of Archaeology, Ancient History and Conservation, at Uppsala University, is located at two campuses: Engelska parken in Uppsala and Campus Gotland in central Visby.…Some of our courses are co-taught via video link lectures on both campuses.」) |
| CLM-000116 | 博士延伸:学院设四个博士项目(含 Conservation);博士四年全职(可兼读延长);论文为专著或同行评审论文集;主+副导师与年度更新的个人学习计划(ISP);博士为四年雇佣;不接受直接申请——三条路径:学院发布职位(院系经费,四年全薪)/ 私人基金会奖学金(如 Berit Wallenberg,每年一次)/ 研究项目内设博士职位(VR、FORMAS 等资助) | **Verified**(E3,SRC-000040「The completion of a doctorate should take four years of full-time study (longer, part-time options are also available).…Every full-time doktorand is offered a four-year employment contract, the length of time that a PhD should take to complete.…we do not accept direct, unsolicited doctoral applications.」 学院博士培养页) |
| CLM-000117 | 保护学博士培养总纲 2026-09-01 起生效(HISTFILFAK 2026/22,2026-08-25 院系委员会通过);特殊入学条件 = 「Conservation 或同等的二阶学位」——本项目学位直接满足;博士学位成果要求按瑞典《高等教育条例》附件 2 全文(广博系统知识、方法能力、独立批判、论文形成显著知识贡献、学术诚信判断等) | **Verified**(E3,SRC-000041「This syllabus was established by the Board of the Faculty of Arts on 25 August 2026, and takes effect on 1 September 2026.…A person meets the special entry requirements if he or she has been awarded a second-cycle qualification in Conservation or equivalent, or if he or she has acquired substantially equivalent knowledge in some other way in Sweden or abroad (cf. HEO Ch. 7 Sec. 40).」 总纲 PDF) |
| CLM-000118 | 学习环境:Campus Gotland 位于 Visby 市中心海滨;中世纪老城为 UNESCO 世界遗产;哥特兰古代遗迹密度为瑞典各县两倍(90+ 中世纪教堂、200 中世纪石屋、维京银窖等);学生社团 Rindi(全校)与 Gotark(考古) | **Verified**(E3,SRC-000042「Campus Gotland is located at the centre, by the ocean in Visby.…Outside the well-preserved medieval town, a UNESCO World Heritage, is the grandiose Gotlandic cultural landscape with its rich ancient remains from all ages.…In relation to its size, Gotland has double the amount of ancient remains than any other county in Sweden, housing extensive burial- and settlement remains, large Bronze Age mounds, unique stone house foundations from the Iron Age, over 90 medieval churches and 200 medieval stone houses.」) |
| CLM-000119 | 保护学(kulturvård)研究方向 = 「Hållbar förvaltning av kulturarv(文化遗产的可持续管理)」;研究覆盖文化遗产、可持续性、循环经济、战争与冲突、建筑与物件;最大外部资助方为瑞典能源署、瑞典研究理事会与欧盟委员会;项目含 CLIC(遗产适应性再利用的循环模式)、教堂温和供暖与中世纪教堂石灰砂浆长期管理方法、气候控制新方法、Next Generation Solutions、Forskarskola Campus Gotland | **Verified**(E3,SRC-000043「Inom ämnet kulturvård bedrivs forskningsprojekt som täcker både kulturarv, hållbarhet, cirkulär ekonomi, krig och konflikter, byggnader och föremål.…Forskningsverksamheten inom kulturvård är inriktad mot Hållbar förvaltning av kulturarv…De största externa finansiärerna är idag Energimyndigheten, Vetenskapsrådet samt EU-kommissionen.」;具体项目页面待逐项打开核实) |
| CLM-000120 | 学院共五个硕士项目:考古学;古典考古与古代史;埃及学;全球环境史;文化遗产与可持续性(本项目与全球环境史设于 Visby) | **Verified**(E3,SRC-000044「Master's programme in Archaeology (Uppsala and Visby) Master's programme in Classical Archaeology and Ancient History (Uppsala) Master's programme in Egyptology (Uppsala) Master's programme in Global Environmental History (Uppsala) Master's Programme in Cultural Heritage and Sustainability」) |

## 博士延伸与学院深挖主张(2026-12-29 第二轮)

| 编号 | 主张 | 状态与证据 |
|---|---|---|
| CLM-000121 | UU 学院治理:由院长任命的 prefekt 任期三年并主持学院董事会;董事会含各学科、技术/行政与学生代表;三级 studierektorer(本科/硕士/博士各一);教师会议(lärarkollegier)讨论课程设置与改进 | **Verified**(E3,SRC-000045「Här presenterar vi hur institutionen är organiserad med styrelse, ledningsgrupp och lärarkollegier.…Vi har tre studierektorer, en för varje nivå: studierektor för grundutbildning, för avancerad nivå och för forskarutbildning.」) |
| CLM-000122 | SuHRF(Sustainable Heritage Research Forum)是保护学跨学科研究与协作的发起/建设平台,专注可持续发展,由 Campus Gotland 规划委员会资助——本项目同校区的学术生态入口 | **Verified**(E3,SRC-000047「Forskningsforumet SuHRF är en plattform och arena för initiering, uppbyggnad och etablering av tvärvetenskaplig forskning och samverkan inom området kulturvård, med ett särskilt fokus på hållbar utveckling.…Forumet finansieras av Planeringsrådet för Campus Gotland.」) |
| CLM-000123 | 学院《博士项目手册》(PhD Programmes Guidelines)2019-08-21 通过、2025-10-13 最近修订(31 页,PDF),覆盖目标、结构(指导/专著或论文集/ISP/两年注册与活动报告/必修选修课程/延期)、论文与答辩程序 | **Verified**(E3,SRC-000048「PhD Programmes Guidelines Department of Archaeology, Ancient History, and Conservation Approved by the board of the Department of Archaeology and Ancient History 2019-08-21 Last revised by the board of the Department of Archaeology, Ancient History, and Conservation 2025-10-13」;细节待精读) |
| CLM-000124 | 哥德堡大学保护系博士项目:论文题目覆盖文化遗产物件保护、工艺科学(craft sciences)、建成环境与景观;面向保护学或相关领域学位者;毕业面向学界内外就业 | **Verified**(E3,SRC-000049「The breadth and complexity of the field of conservation are reflected in the variation in doctoral thesis topics at the Department of Conservation.…As a doctoral student in conservation, you can, for example, conduct research into the conservation of cultural heritage objects, craft sciences, or the built environment and the landscape.…Our PhD program in conservation is aimed at those who have a degree in conservation or another degree in a related field.」) |
| CLM-000125 | 约克大学考古系研究生(含研究型学位):与系内其他学科、跨校及国际机构合作,部分课程支持远程学习 | **Verified**(E3,SRC-000050「Study with us and join a thriving, friendly academic community. Collaborate with archaeologists, students from other disciplines across the University, and institutions internationally. Some of our courses are available by distance learning.」;具体学位与奖学金待深挖) |
| CLM-000126 | 北京大学考古文博学院:考古学专业创建于 1922 年(师资以 16 教授、10 副教授为骨干),招收本硕博并有博士后流动站;文物与博物馆学专业 1988 年创办 | **Verified**(E3,SRC-000051「考古学专业创建于1922年，是北京大学具有悠久历史的专业。专业现有以16名教授和10名副教授为骨干组成的专业师资队伍，除招收来自国内外的本科生外，还招收硕士生和博士生…本专业是为了适应国家博物馆事业发展的需要而在1988年创办的专业。专业创办至今，在国内外同行的支持和帮助下，已经拥有一支博物馆学的专业教师队伍」;博士点专业目录与导师名单待深挖) |
