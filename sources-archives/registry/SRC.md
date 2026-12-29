# DB01 · Sources & Literature — 来源资料登记(种子数据)

> 每条记录格式对齐 `../data-infrastructure/schema/02-data-dictionary.md` 的 DB01 表定义。
> 访问日期:首次均为 2026-12-27;**2026-12-29 全量回源重取**(方法、HTTP 状态、校验和与逐条引文比对结果见 `VERIFY-LOG.md`),各记录的 `last_checked_at` / `file_checksum` 行为该次重取的日期与抓取字节校验和(校验和为重取副本的 sha256,副本不入库)。页面状态「开放」(公开可访问,无登录)。

## SRC-000001 · Lagrelius Collection — IUGS Geoheritage 官方登记页

| 字段 | 值 |
|---|---|
| title | Lagrelius Collection — IUGS Geo-collections designation record |
| creator | International Union of Geological Sciences (IUGS), International Commission on Geoheritage |
| source_type | S01 官方机构资料 / 国际科学组织登记记录 |
| source_category | S01(官方机构资料) |
| publication_date | 2026(第三批 100 个 IUGS Geological Heritage Sites 公布后) |
| historical_period | 20 世纪初至今(收藏形成 1918–1923) |
| language | en |
| repository | IUGS / Museum of Evolution, Uppsala University |
| identifier | URL(无 DOI) |
| url | https://iugs-geoheritage.org/geo-collections/lagrelius-collection/ |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © 2026 IUGS International Commission on Geoheritage;引用须注明来源 |
| evidence_level | E3 |
| reliability_notes | 认定机构的第一手登记记录;对「收藏规模、协议、历史」等事实属 E3;对学术评价(holotype 占比等)引用 Mateer & Lucas 1985、Romgard 2018、Ebbestad & Romgard 2021、Sun 2024 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:5d60c03084cdfc0e718063788913106f161997783137d320b05d6a7c952356b6(重取副本 850968 字节;副本不入库) |

**内容摘要(提取要点):**
- 收藏约 6,000 件中国化石:更新世/新近纪哺乳类(约 1–9 百万年前)与白垩纪恐龙、龟鳖、鱼类(73–140 百万年前)。
- 1918–1923 年间 800+ 箱化石运至乌普萨拉;源于中瑞政府间双边协议;现为**中国以外最大的中国脊椎动物化石收藏**,受常设双边政府协议约束。
- 领导者:瑞典地质学家 Johan Gunnar Andersson(1914 年受聘为中华民国政府矿业顾问)与地质调查所所长丁文江(Ding Wenjiang)。
- 收藏以资助人、瑞典宫廷官员 Axel Lagrelius 命名;存放于 1932 年专建的「化石殿堂」建筑。
- 含大量模式标本与正模标本(Mateer & Lucas 1985);最早被描述的两件中国恐龙;Hipparion 动物群;周口店出土的 4 枚北京人牙齿(1921 年发现,Sun 2024)。
- 相关学术文献:Paleontologica Sinica(瑞典资助、在中国创刊);Romgard 2018;Ebbestad & Romgard 2021。

## SRC-000002 · Global geological heritage at "Pallen" — 乌普萨拉大学进化博物馆新闻(2026-11-03)

| 字段 | 值 |
|---|---|
| title | Global geological heritage at "Pallen" |
| creator | Museum of Evolution, Uppsala University(编辑:Monika Myrdal) |
| source_type | S01 官方机构资料 / 大学博物馆新闻 |
| source_category | S01(官方机构资料) |
| publication_date | 2026-11-03 |
| language | en(另有瑞典文版) |
| repository | Uppsala University |
| url | https://www.uu.se/en/museum-of-evolution/news/archive/2026-11-03-global-geological-heritage-at-pallen |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © Uppsala University |
| evidence_level | E3 |
| reliability_notes | E3;机构对自身收藏与认定事件的正式表述;「科学描述过的化石存乌普萨拉、其余留中国」的分割条款在此页有第一手表述 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:39eccb578e9385af3f86b99a165632faf883142e8059b504310dccb3a03bd5f1(重取副本 105783 字节;副本不入库) |

**内容摘要:** IUGS 将 Lagrelius 收藏认定为 Global Geological Heritage Collection,为北欧唯一;颁奖典礼 2026-11-04 至 08 于葡萄牙 Algarvensis Geopark,博物馆方 Jan Ove R. Ebbestad 出席;「Uppsala today houses the largest collection of fossil Chinese vertebrates outside of China, based on a mutually binding agreement」;含 Hipparion 动物群、最早两件中国恐龙(Euhelopus zdanskyi、Tanius sinensis)、Zdansky 发现的北京人牙齿(1926 年 10 月公布,距今恰约百年)。

## SRC-000003 · Unique fossil collection designated a heritage collection — 乌普萨拉大学新闻(2026-12-14)

| 字段 | 值 |
|---|---|
| title | Unique fossil collection designated a heritage collection |
| creator | Uppsala University(作者:Åsa Malmberg) |
| source_type | S01 官方机构资料 / 大学新闻 |
| source_category | S01(官方机构资料) |
| publication_date | 2026-12-14 |
| language | en |
| url | https://www.uu.se/en/news/2026/2026-12-14-unique-fossil-collection-designated-a-heritage-collection |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © Uppsala University |
| evidence_level | E3 |
| reliability_notes | E3;馆长 Mats Eriksson、策展人 Anette Högström 的直接引述;对 2011 年开箱发现、二战失踪等细节是最新机构表述 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:0a5c26f701296844ef58dc6b40f71b5611b96d3a15d7e6ec3d8ba2925035fec2(重取副本 122714 字节;副本不入库) |

**内容摘要:** 1918–1923 年 800+ 箱化石依中瑞政府合作协定运抵;中国脊椎动物化石收藏为境外最大;IUGS 认定 Global Geological Heritage Collection;Ott Zdansky 1921 年由乌普萨拉大学古生物学系派往周口店,首周即发现人类牙齿;4 枚北京人牙齿约 40 万年前,为二战前发掘的唯一现存遗物;2011 年开封未开启的箱中再发现一枚北京人牙齿;Tanius sinensis 尾椎带愈伤咬痕(疑为霸王龙近亲);Euhelopus zdanskyi 为世界唯一标本。

## SRC-000004 · Östasiatiska museet — 世界文化博物馆系统·收藏介绍页

| 字段 | 值 |
|---|---|
| title | Museernas samlingar — Östasiatiska museet(瑞典文) |
| creator | Statens museer för världskultur / National Museums of World Culture(瑞典国家世界文化博物馆系统) |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| publication_date | 未注明(页面现时版本) |
| language | sv(引用语言,保留原文) |
| url | https://production.varldskulturmuseerna.se/samlingarna/museernas-samlingar/ostasiatiska-museet/ |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © Världskulturmuseerna |
| evidence_level | E3 |
| reliability_notes | E3;机构对自身收藏史的第一手表述;瑞典文原文为引用语言 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:93ab5e2d0fe09ef63d6de2980103723651e9851a70b711b7b0861e5bbaac8e5e(重取副本 22318 字节;副本不入库) |

**内容摘要(原文关键句):** 「Östasiatiska museets historia börjar 1926 med grundandet av Östasiatiska samlingarna…」(馆史始于 1926 年东亚收藏之创立);「Samlingarna bygger bland annat på Johan Gunnar Anderssons arkeologiska undersökningar i Kina 1920–1924.」(收藏以安特生 1920–1924 年中国考古调查为基础);1959 年并入 Nationalmuseum 东亚收藏,1963 年于斯德哥尔摩 Skeppsholmen 现址开馆;中国收藏约 30,000 件为馆外最大(「I dag är museets Kinasamling den största utanför landet självt」),日本约 4,500 件、蒙古约 1,500 件、印度约 1,160 件。

## SRC-000005 · Digitaliseringsprojekt Johan Gunnar Andersson — 世界文化博物馆系统·数字化项目页

| 字段 | 值 |
|---|---|
| title | Digitaliseringsprojekt Johan Gunnar Andersson(瑞典文) |
| creator | Statens museer för världskultur |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| publication_date | 2025 年秋(项目执行时间;页面现时版本) |
| language | sv |
| url | https://production.varldskulturmuseerna.se/samlingarna/digitalisering/digitaliseringsprojekt-johan-gunnar-andersson/ |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © Världskulturmuseerna |
| evidence_level | E3 |
| reliability_notes | E3;对安特生收藏规模(约 55,000 件)与 2025 数字化项目(30,000+ 件、约 26,000 张照片)的第一手表述 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:cba0a5f7303d88385225b456c0d2857e8f4ce3335bb58e4847e5861ea6e1ddce(重取副本 22067 字节;副本不入库) |

**内容摘要:** 安特生 1910 年代受聘于中国政府从事地质调查,1920 年代扩展为大规模考古发掘,共发现 50 余处史前遗址,很大程度上奠定了中国考古学基础;出土物在瑞典与中国间分配;1926 年瑞典部分成为 Östasiatiska samlingarna 的基础;安特生收藏约 55,000 件,占馆藏总数一半以上,为**中国以外最大的中国新石器时代材料收藏**;2025 年秋数字化项目处理 30,000+ 件个体(主要为陶片),拍摄约 26,000 张照片,现可通过馆方收藏数据库 Carlotta 检索。

## SRC-000006 · Questions and Answers About the Reopening — 远东文物博物馆问答页(2026 年重开后)

| 字段 | 值 |
|---|---|
| title | Questions and Answers About the Reopening of the Museum of Far Eastern Antiquities |
| creator | Östasiatiska museet(Statens museer för världskultur) |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| publication_date | 2026-09(重开日期 2026-09-19) |
| language | en |
| url | https://www.ostasiatiskamuseet.se/en/visit/Q-A/ |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © Östasiatiska museet |
| evidence_level | E3 |
| reliability_notes | E3;「China Before China」展(2004 年开幕,20 余年后撤展)的机构表述 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:be4520e43f9534f0dcbed3e7c7e8674900cba1ee19500b6a5fae6e7cad2dae1a(重取副本 23927 字节;副本不入库) |

**内容摘要:** 博物馆 2026-09-19 重开(闭馆两年余);新展「In Our Lives – Asian Cultural Heritage in Motion」;《China Before China》展于 2004 年开幕、20 余年后撤展,藏品仍在馆内,研究、数字化与国际合作继续。

## SRC-000007 · Swedish East India Company Archive — 哥德堡大学图书馆数字档案首页

| 字段 | 值 |
|---|---|
| title | Swedish East India Company Archive(瑞典东印度公司数字档案) |
| creator | Gothenburg University Library(哥德堡大学图书馆) |
| source_type | S06 数字资源 / S02 原始历史档案的数字化 |
| source_category | S06(数字资源) |
| publication_date | 数字档案平台(现时版本) |
| language | en(平台另有瑞典文) |
| url | https://ostindiska.ub.gu.se/en/home |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © Gothenburg University Library;档案影像的使用条件需按其条款确认 |
| evidence_level | E3 |
| reliability_notes | E1–E3:档案原件数字化(船员工资册、航海日志、日记、公司文件);对「>10,000 页」为平台首页第一手表述 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:1477507950d14a4ca4fd3c9bfacac786adba174e57037046365f74fdf3da10ae(重取副本 15211 字节;副本不入库) |

**内容摘要:** 馆藏瑞典东印度公司档案包括手写船员名册( muster rolls)、航海日志、日记及其他公司记录,数字化材料总计超过 10,000 页;是瑞典现存最大的该公司档案集合(据平台首页)。核心时期对应对话 [11] 案例 C(1731–1813)。

## SRC-000008 · Master's Programme in Cultural Heritage and Sustainability — 乌普萨拉大学官方项目页

| 字段 | 值 |
|---|---|
| title | Master's Programme in Cultural Heritage and Sustainability |
| creator | Uppsala University |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| publication_date | 招生季 2026/2027(现时版本) |
| language | en |
| url | https://www.uu.se/en/study/programme/masters-programme-cultural-heritage-and-sustainability |
| access_status | 开放 |
| access_date | 2026-12-27 |
| rights | © Uppsala University |
| evidence_level | E3 |
| reliability_notes | E3;对话 [2] 所引链接的官方页面,直接核实 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:39d3682b268b02f4a4bdbbbec2147ad647afbda8a6ff62a06c82633ab9204537(重取副本 151700 字节;副本不入库) |

**内容摘要:** 硕士项目 120 学分,于乌普萨拉大学哥特兰校区(Visby)授课,英语,秋季入学;主修领域为 Conservation(60 学分要求);需提交 1 页 statement of purpose;培养方向包括遗产地管理、可持续旅游、文化规划、区域与城市发展。

## 阶段 B 机构目录来源(2026-12-27 访问核实,均为官方页,E3)

### SRC-000009 · Röhsska museet 官网首页(英文)

| 字段 | 值 |
|---|---|
| title | Röhsska museet - Museum of Design and Craft |
| creator | Röhsska museet, Gothenburg |
| source_type | S01 官方机构资料 / 博物馆官网 |
| source_category | S01(官方机构资料) |
| language | en(另有 sv) |
| url | https://rohsska.se/en/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © Röhsska museet |
| evidence_level | E3 |
| reliability_notes | E3;中国收藏的规模/来源细节需查其 Collection 子页(下一轮) |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:55ab4b2c76025e9253645e954fa4e09fbb266d632d1baadefebd63d11d7db900(重取副本 134689 字节;副本不入库) |

### SRC-000010 · The Chinese Pavilion — Kungliga slotten(瑞典王室官网,英文)

| 字段 | 值 |
|---|---|
| title | The Chinese Pavilion - Kungliga slotten |
| creator | Royal Court of Sweden(瑞典王室) |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | en / sv / fi |
| url | https://www.kungligaslotten.se/english/royal-palaces-and-sites/the-chinese-pavilion.html |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © Royal Court of Sweden |
| evidence_level | E3 |
| reliability_notes | E3;**CLM-000101 部分证实**:1753 年 Adolf Fredrik 赠王后 Lovisa Ulrika 的生日礼物(「One July evening in 1753, Queen Lovisa Ulrika was surprised with a fantastic birthday present. In the far section of Drottningholm Palace Park, King Adolf Fredrik had secretly had a summer palace built in the Chinese style.」);1763 年重建之说此页未载,待补另一来源 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:67903ba4edf7387e9f0daa71de6063c19e0998e8f1916defffa08c0433839011(重取副本 153597 字节;副本不入库) |

### SRC-000011 · Etnografiska museet 官网(英文)

| 字段 | 值 |
|---|---|
| title | Etnografiska museet - Museum of Ethnography |
| creator | Statens museer för världskultur |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | en / sv |
| url | https://www.etnografiskamuseet.se/en/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © Världskulturmuseerna |
| evidence_level | E3 |
| reliability_notes | E3;Hedin 收藏的具体清单待查其收藏数据库(Carlotta) |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:3e09486d83661f07500cab69d7f782aeb782e65350f45d5088ae5f2d208c6307(重取副本 25185 字节;副本不入库) |

### SRC-000012 · 中国国家博物馆官网

| 字段 | 值 |
|---|---|
| title | 中国国家博物馆官方网站 |
| creator | 中国国家博物馆 |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | zh |
| url | https://www.chnmuseum.cn/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © 中国国家博物馆 |
| evidence_level | E3 |
| reliability_notes | E3;瑞典相关藏品(工业产品、仪器)检索待下一轮 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:2d7f12f16039dbbb3a72e516efcb9823028c8acec9e9e11c073e254352ce2cef(重取副本 111560 字节;副本不入库) |

### SRC-000013 · 中国国家图书馆官网

| 字段 | 值 |
|---|---|
| title | 中国国家图书馆 · 首页(馆藏目录/读者云门户) |
| creator | 中国国家图书馆 |
| source_type | S01 官方机构资料 / S06 数字资源入口 |
| source_category | S01(官方机构资料) |
| language | zh |
| url | https://www.nlc.cn/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © 中国国家图书馆 |
| evidence_level | E3 |
| reliability_notes | E3;历史期刊与考察记录检索待下一轮(民国报刊库等) |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:91ba4b6e6b97ff3155ad669faf9d3ab415660128b1ea10817c368a435161c335(重取副本 70385 字节;副本不入库) |

### SRC-000014 · 中国社会科学院考古研究所官网

| 字段 | 值 |
|---|---|
| title | 中国社会科学院考古研究所 |
| creator | 中国社会科学院考古研究所 |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | zh |
| url | http://kaogu.cssn.cn/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © 中国社会科学院 |
| evidence_level | E3 |
| reliability_notes | E3;安特生/中瑞考古相关成果与档案线索待检索 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:5b2e931c35657d44a8ac263cc13dce27dff95ef09a24b2f96a874e165ac018cf(重取副本 86440 字节;副本不入库) |

### SRC-000015 · 中国科学院古脊椎动物与古人类研究所官网

| 字段 | 值 |
|---|---|
| title | 中国科学院古脊椎动物与古人类研究所 |
| creator | IVPP |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | zh(有 English 入口) |
| url | http://www.ivpp.cas.cn/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © IVPP |
| evidence_level | E3 |
| reliability_notes | E3;CLM-000012(UU 合作、三维扫描)待以该站新闻/合作栏目核实 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:adb44353240ec3b8b774f1341fda7e94c06990a0687d1423c0291625e0d941f9(重取副本 64804 字节;副本不入库) |

### SRC-000016 · 河南省文物考古研究院官方简介页(河南省文旅厅)

| 字段 | 值 |
|---|---|
| title | 河南省文物考古研究院 - 河南省文化和旅游厅 |
| creator | 河南省文化和旅游厅 |
| source_type | S01 官方机构资料(机构简介) |
| source_category | S01(官方机构资料) |
| publication_date | 2022-08-25 |
| language | zh |
| url | https://hct.henan.gov.cn/2022/08-25/2567330.html |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © 河南省文化和旅游厅 |
| evidence_level | E3 |
| reliability_notes | E3;院址:郑州市管城回族区陇海北三街 9 号;职能含全省文物考古调查/勘探/发掘/保护、华夏考古实验室建设等。研究院自有官网(www.hnswwkgyjy.cn)本机不可达,记待复核 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:a5f3b351135d8a20b57a43d5ef1c03b9c43bae6b4150e1cf3add4dfa6cb82f33(重取副本 7745 字节;副本不入库) |

### SRC-000017 · 仰韶村国家考古遗址公园官网(仰韶文化博物馆)

| 字段 | 值 |
|---|---|
| title | 仰韶村国家考古遗址公园-官网 |
| creator | 仰韶村国家考古遗址公园 / 仰韶文化博物馆 |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | zh |
| url | https://www.yangshaosite.cn/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © 仰韶村国家考古遗址公园 |
| evidence_level | E3 |
| reliability_notes | E3;仰韶文化博物馆位于三门峡市渑池县;安特生发掘仰韶村(1921)与馆方叙事的关系待核 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:c1dec0b852370021cb438652e074645e573038422df9730f7e45e6e1c5b68fa1(重取副本 4554 字节;副本不入库) |

### SRC-000018 · 周口店北京人遗址博物馆官网

| 字段 | 值 |
|---|---|
| title | 周口店北京人遗址博物馆(中/英/日三语) |
| creator | 周口店北京人遗址博物馆 |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | zh / en / ja |
| url | https://zkd.cn/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © 周口店遗址博物馆 |
| evidence_level | E3 |
| reliability_notes | E3;首页为 JS 壳(225B),内容页可直达(如 zkd.cn/pc/news/newslist);北京人牙齿出土背景与馆方叙事核对待下一轮 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:d80ea809b684770418418f9566feb0356159ce032d481ba78feee4382fafc5d3(重取副本 225 字节;副本不入库) |

## 深化轮新增(2026-12-27)

### SRC-000019 · Hein et al. 2026,"Excavating Andersson",Antiquity(Cambridge Core)

| 字段 | 值 |
|---|---|
| title | Excavating Andersson: unlocking forgotten treasures in the Museum of Far Eastern Antiquities (MFEA), Stockholm |
| creator | Anke Hein 等(牛津大学等;资助含 John Fell Fund、NSF 231673、中国国家社科基金 23AH018、河南省研究支持计划 2025-CXTD-03) |
| source_type | S03 学术文献(同行评审期刊 Antiquity) |
| source_category | S03(学术文献) |
| publication_date | 2026 |
| language | en |
| url | https://www.cambridge.org/core/journals/antiquity/article/excavating-andersson-unlocking-forgotten-treasures-in-the-museum-of-far-eastern-antiquities-mfea-stockholm/824802AFFCC7CCE09C32E96BC20CC978 |
| access_status | 开放(摘要与正文可读) · access_date 2026-12-27 |
| rights | © Antiquity / Cambridge University Press |
| evidence_level | E2 |
| reliability_notes | **E2**(同行评审);摘要级核实。要点:2025-05 前盘点 680 箱(67 地点)、123 件完整陶器、87 箱档案;重建 3 遗址发掘信息(如 Machangyan);档案含分配收藏谈判文件;白万玉等中方成员贡献识别中;残留物分析因方法所限弃用,改用生产痕迹与使用改造分析 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:b4d0603a210908e5cbe318cdce675db54adbedec433840a118cd9914dcb9c5b2(重取副本 1069157 字节;副本不入库) |

### SRC-000020 · Röhsska museet Collection 页(英文)

| 字段 | 值 |
|---|---|
| title | Collection - Röhsska museet |
| creator | Röhsska museet |
| source_type | S01 官方机构资料 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://rohsska.se/en/collection/ |
| access_status | 开放 · access_date 2026-12-27 |
| rights | © Röhsska museet |
| evidence_level | E3 |
| reliability_notes | E3;馆藏约 50,000 件(设计/工艺/时尚),>10,000 件可在线检索;中国部分规模待其数字目录检索 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:9a2b442a395705862dc94148ed13adc9dc047986930c41b2c76e3febf22d25a4(重取副本 61736 字节;副本不入库) |

## 验证轮 2 新增来源(2026-12-27 晚)

### SRC-000021 · Chinese-Swedish partnerships study fossils in Uppsala — UU 新闻(2024-10-31)

| 字段 | 值 |
|---|---|
| creator | Uppsala University |
| source_type | 新闻稿(大学官网) |
| source_category | S01(官方机构资料) |
| language | en |
| publication_date | 2024-10-31 |
| url | https://www.uu.se/en/news/2024/2024-10-31-chinese-swedish-partnerships-study-fossils-in-uppsala |
| access_status | 开放 · access_date 2026-12-27 · rights © UU · evidence_level **E3** |
| reliability_notes | 对话 [11] 所引「2024 年资料」即此页。要点:IVPP 研究者 Qin-Qin Shi(3D 扫描羚羊头骨)与 Danhui Sun(拍摄 100+ 标本)2024 秋在馆;「around 20,000 specimens from China covering several hundred species」(注意与 IUGS 约 6,000 件的口径差异,待查);Benjamin Kear 谈 holotype 数字化,中瑞联合项目获 CSC 资助;2025 年与 IVPP 联合培养博士生(化石长颈鹿演化);西北大学李扬帆 9 个月博士后访学;社科院博士生 Li Ruijie:「Sweden was the first to start collaborating with China in this area.」 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:23a17bfe5632beb41b5b87af61b273b2d642ad7552a391ee9d3fcf08f35d5567(重取副本 124124 字节;副本不入库) |

### SRC-000022 · The Chinese Pavilion: A history — 瑞典王室官网(2018-04-12)

| 字段 | 值 |
|---|---|
| creator | Kungliga slotten / Royal Court of Sweden |
| source_type | 官网文章(机构历史页) |
| source_category | S01(官方机构资料) |
| language | en |
| publication_date | 2018-04-12 |
| url | https://kungligaslottet.se/english/articles-movies-360/chinese-pavilion/2018-04-12-the-chinese-pavilion-a-history.html |
| access_status | 开放 · access_date 2026-12-27 · rights © Royal Court · evidence_level **E3** |
| reliability_notes | 中国宫历史的一手表述:1753-07-24(王后 34 岁生日)赠礼,七岁王储 Gustav(III)扮中国王子呈金钥匙;原建筑 1763 年因「fungus」拆除,Adelcrantz 设计重建;室内存中国瓷器、漆器、丝绸 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:3b4cf42045cbba4f3e8705e93d2ac3e730d3512de7ce0d1b7b5150199d41c0ac(重取副本 98896 字节;副本不入库) |

### SRC-000023 · Sven Hedin Foundation — Collections(基金会官网)

| 字段 | 值 |
|---|---|
| creator | Sven Hedin Foundation |
| source_type | 基金会官网页面(收藏介绍) |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://svenhedinfoundation.org/collections/ |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E3** |
| reliability_notes | Hedin 收藏分布与流转的权威表述:民族志博物馆藏最大宗(1927–35 考查团,入藏号 1935.50);考古材料 1950 年代初分批归还中国(今北京中国国家博物馆);额济纳汉简经华盛顿转存台北中央研究院;早期塔里木考古收藏(1896 丹丹乌里克、1901 楼兰)早已捐赠 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:e0c273ffc98a19f40ab76b5d6d7323f742fdb68626b4fb25fef0dae51ec63bc0(重取副本 80845 字节;副本不入库) |

### SRC-000024 · 远东文物博物馆 Bildarkiv — Sirén 档案材料记录(kulturarvsdata.se RDF 10837794)

| 字段 | 值 |
|---|---|
| title | Påsikt i Osvald Siréns arkivmaterial, 110353-110430 ("box 122") — SMVK-OM Bildarkiv 10837794 |
| creator | Statens museer för världskultur — Östasiatiska museet |
| source_type | 档案目录记录(图像档案,含箱号;RDF/XML 编目记录) |
| source_category | S04(收藏目录) |
| language | sv |
| identifier | kulturarvsdata.se 记录号 10837794;Bildarkivnummer 110357 |
| url | https://kulturarvsdata.se/SMVK-OM/Bildarkiv/rdf/10837794 |
| access_status | 开放(RDF/XML 记录直接可取;HTML 版与 Carlotta 页面为脚本壳,纯 HTTP 不可读) · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | Sirén 档案材料存远东文物博物馆 Bildarkiv,按箱编目(本记录为「box 122」,110353–110430 号)。**链接变更**:原登记 `https://kulturarvsdata.se/SMVK-OM/Bildarkiv/` 于 2026-12-29 重取返回 HTTP 404,改指上列活记录;原记「box 134–138」未能复现,保留为待核。**权利**:本记录 mediaLicense 为 CC0、版权已过期;原记「部分影像 CC BY-NC-ND」未能复现——权利按件而异,使用前逐件核对。文书档案(著作原始手稿等)由 SRC-000034 证实 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:546bf56b5d155ede4e402d2f0c22e55b7e47241693e80d2e9d71018e97869208(重取副本 7902 字节;副本不入库) |

### SRC-000025 · Kopp med fat ur Gripsholmsservisen — Nationalmuseum 藏品库

| 字段 | 值 |
|---|---|
| creator | Nationalmuseum |
| source_type | 藏品目录记录(单件) |
| source_category | S04(收藏目录) |
| language | sv |
| url | https://collection.nationalmuseum.se/sv/collection/item/216056/ |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E3** |
| reliability_notes | Gripsholm 餐具组存世件确证(Nationalmuseum 藏多件;另有远东文物博物馆与王室 Husgerådskammaren 藏件);完整流转史(1776 Terra Nova、700+ 件、1819 拍卖、Karl XV 回购)见 Nordiska museet DiVA 文章「Till Gripsholmservisens historia」,待读原文 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:faf8cfceca29f5dd5763e61b8b0bcc07bb340774bdf89738a0db44020ed3175c(重取副本 19626 字节;副本不入库) |

### SRC-000026 · Inspiration Östasien — Röhsska 展介(svensktkulturarv.se)

| 字段 | 值 |
|---|---|
| creator | Röhsska museet(经 svensktkulturarv.se 收录) |
| source_type | 展介页(经 svensktkulturarv.se 收录) |
| source_category | S01(官方机构资料) |
| language | sv |
| url | http://svensktkulturarv.se/goeteborg/roehsska-museet/inspiration-oestasien |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E3** |
| reliability_notes | 馆方表述:「Museets kinesiska samling är en av de äldsta museisamlingarna i Europa med stort kulturhistoriskt värde」;最老藏品 = Banshan 陶器(公元前 2500 年);收藏基础 = 1900 年代初 Thorild Wulff 领队的中国采集之旅;东亚工艺展设于 1916 年开馆以来的三楼 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:a619c49f5c1eb838566f288e3052f44290a96a0beca9d65a9a2cdf9e17200f8b(重取副本 25736 字节;副本不入库) |

### SRC-000027 · Svensk-kinesiskt samarbete kring fossiler i Uppsala — UU 新闻瑞典文版(2024-10-31)

| 字段 | 值 |
|---|---|
| creator | Uppsala University |
| source_type | 新闻稿(大学官网,瑞典文版) |
| source_category | S01(官方机构资料) |
| language | sv |
| url | https://www.uu.se/medarbetare/nyheter/2024/2024-10-31-svensk-kinesiskt-samarbete-kring-fossiler-i-uppsala |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E3** |
| reliability_notes | 英文版(SRC-000021)的瑞典文版,含英文版未载的保护挑战引述:Benjamin Kear「En stor utmaning för Evolutionsmuseet är att bevara dessa vetenskapligt betydelsefulla fossilsamlingar. Vi är i desperat behov av infrastrukturellt stöd och strävar efter att öka medvetenheten genom våra nya spännande samarbeten med kinesiska partnerinstitutioner.」——对话 [11] 的「保护基础设施挑战」由此核实 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:a4d83a5fde61656c79bb606785683ae75086849bd59dbb60e0d968b17f99e0cd(重取副本 172995 字节;副本不入库) |

### SRC-000028 · 河南省文物考古研究院官方简介页(河南省文旅厅,2008-05-04)

| 字段 | 值 |
|---|---|
| creator | 河南省文化和旅游厅 |
| source_type | 政府机构简介页 |
| source_category | S01(官方机构资料) |
| language | zh |
| publication_date | 2008-05-04 |
| url | https://hct.henan.gov.cn/2008/05-04/747304.html |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E3** |
| reliability_notes | 「河南省文物考古研究院成立于1952年6月,其前身为河南省文化局文物工作队,1981年2月改名为河南省文物研究所,1994年12月更名为文物考古研究所,2012年10月更名为河南省文物考古研究院」;12 个科室;院址郑州市陇海北三街九号;办有《华夏考古》编辑部 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:01712968150baee7dd69f5be3fc8a9deeaa1ec78d82ad2a5f37ea49f3ce3843c(重取副本 7354 字节;副本不入库) |

### SRC-000029 · JACAR Ref. B02032937000 — 外务省外交史料馆档案(瑞典火柴在华)

| 字段 | 值 |
|---|---|
| title | ５．在支敵性商社ニ於ケル瑞典人ノ利益保護ニ関スル件(在上海「瑞典マッチ会社」ノ件ヲ含ム)/昭和16年12月31日から昭和17年2月9日 |
| creator | 日本外务省外交史料馆(JACAR 亚洲历史资料中心) |
| source_type | **S02 原始历史档案** |
| source_category | S02(原始历史档案) |
| publication_date | 1941-12-19(资料作成);案卷 A.7.0.0.9-26-3 |
| language | ja+en(目录元数据为日文;所收瑞典公使馆备忘录为英文,引文取自英文正文) |
| url | https://www.jacar.archives.go.jp/das/meta/B02032937000 |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E1** |
| reliability_notes | 本仓库第一条 **E1 级档案来源**。内含瑞典公使馆备忘录英文原文,确认瑞典火柴公司 1915 年起涉足中国火柴贸易、上海代表设立瑞中洋行与 Cathay Match Co.、1928-09 收购日资燧生厂、以瑞典机器重建、1931-12 改组为 American–Far Eastern Match Co. |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:17678e3612612286c7dffdd7987f175aa1e14ed0a134e017c169877f30e36fed(重取副本 86178 字节;副本不入库) |

### SRC-000030 · ÖM 藏品记录:隋代佛像(编号 100928)

| 字段 | 值 |
|---|---|
| title | Buddha figur(隋代佛像,SMVK-OM objekt 100928) |
| creator | Statens museer för världskultur — Östasiatiska museet(Carlotta/kulturarvsdata) |
| source_type | 藏品目录记录(单件,XML) |
| source_category | S04(收藏目录) |
| language | sv |
| url | https://kulturarvsdata.se/SMVK-OM/objekt/xml/100928 |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E3** |
| reliability_notes | 原文:「Buddhaskulpturen saknar huvud och händer och är tillverkad i Kina under Sui-perioden」(隋代中国制佛像,头手已失)——馆藏中国佛教雕塑的第一手实物记录示例 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:b81eb1673d9ce89640b8a728601f9f707e2fb7d68dde042a173c9ceb4f244e75(重取副本 5638 字节;副本不入库) |

### SRC-000031 · VKM 档案卡:瑶族道教仪式画(1967.07.0010–0011 系列)

| 字段 | 值 |
|---|---|
| title | Katalogkort — taoistisk toppfigur, Yao(瑞典文档案卡) |
| creator | Statens museer för världskultur — Världskulturmuseet |
| source_type | 档案卡(目录卡,OCR 文本) |
| source_category | S04(收藏目录) |
| language | sv |
| url | https://kulturarvsdata.se/SMVK-VKM/arkiv/xml/1421364 |
| access_status | 开放 · access_date 2026-12-27 · evidence_level **E3** |
| reliability_notes | 档案卡 OCR 文本:「taoistisk. en av de. två toppfigurerna…(se 67…yao). Insamlad av: Peter K.」——瑶族道教神系两幅主神像之一;瑞典藏「水陆画」类仪式的第一手登记 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:27d1c221e960a87f98712e6b5eda16da5071f62a954e7e3ea5937213c1810320(重取副本 2748 字节;副本不入库) |

### SRC-000032 · Bulletin of the Museum of Far Eastern Antiquities No. 82 (2021) — 仰韶发现百年纪念专号

| 字段 | 值 |
|---|---|
| title | Bulletin of the Museum of Far Eastern Antiquities (Östasiatiska Museet), No. 82 — "100th Anniversary of the Discovery of the Yangshao Culture by Johan Gunnar Andersson (1874–1960)", Special edition |
| creator | The Museum of Far Eastern Antiquities, Stockholm(主编:Eva Myrdal) |
| source_type | S03 学术文献(同行评审年刊) |
| source_category | S03(学术文献) |
| publication_date | 2021 |
| language | en |
| url | https://www.smvk.se/siteassets/pdf/bmfea/komplett_190x265-mm_vaerldskulturmuseet_no-82_bmfea_2021_web_221006.pdf |
| access_status | 开放 · access_date 2026-12-28 · evidence_level **E2** |
| reliability_notes | 384 页 PDF 直接下载并读取目录(2026-12-28)。目录(已核):Eva Myrdal, Editor's Preface, pp. 5–22;Jan Romgard, "From Geosciences to Prehistory: J.G. Andersson's Researches in China 1914–1924", pp. 23–64;Chen Yantang & Chen Xi, "From Sima Qian to Johan Gunnar Andersson…", p. 65;Rowan Flad et al, p. 83;Jada Ko, "Remembering Qijiaping…", p. 135;Chenghao Wen, p. 181;Guo Zhiwei et al, p. 209;Anke Hein et al, p. 231;Ole Stilborg & Anke Hein, p. 273;Jennifer Keute et al, p. 321;Limin Huan, "Rethinking Provenance Studies of Painted Neolithic Pottery from Western China", p. 345 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:2d3f62f54eecea8772af94690f040330465d8aa14908deefeb0d97a084a4d711(重取副本 6214517 字节;副本不入库) |

## 补登(2026-12-28 复核轮)

### SRC-000033 · 李学通、李锐洁《履约与权变:安特生、翁文灏在仰韶文化研究中的互动》(《考古》2024 年第 2 期)

| 字段 | 值 |
|---|---|
| title | 履约与权变:安特生、翁文灏在仰韶文化研究中的互动 |
| original_title | 履約與權變:安特生、翁文灝在仰韶文化研究中的互動(CLM-000011 首次登记时的繁体写法;2026-12-29 回源核验发现简体转写误作「履行」,CNKI 题录页与作者学院著作目录 SRC-000035 均作「履约」,已更正) |
| creator | 李学通、李锐洁 |
| source_category | S03(学术文献) |
| source_type | 同行评审期刊论文(《考古》) |
| publication_date | 2024 |
| language | zh |
| identifier | CNKI 文献号 KAGU202402008 |
| url | https://www.cnki.com.cn/Article/CJFDTotal-KAGU202402008.htm |
| access_status | 限制(题录页开放可读;全文需订阅或机构权限) · access_date 2026-12-29 · evidence_level **E2** |
| access_date | 2026-12-29 |
| evidence_level | E2(同行评审期刊;正文未读,仅题录与摘要首句) |
| verification_status | Extracted |
| reliability_notes | **题录级来源**:著录项(作者、题名、刊期、文献号)已于 2026-12-29 在 CNKI 题录页逐项核对(题名「履约与权变」、作者李学通、李锐洁、《考古》2024 年 02 期),并由 SRC-000035 旁证;题录页仅公开摘要首句(「…与中国地质调查所的两」处截断),正文未读。检索摘要所称三项细节(翁与丁文江共同主持地质调查所、与步达生谈判、与赫定谈判)仍为转述级,未写入主张;打开原文并登记页码引文后再用于细节。 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:9f9e40b17cd6b55e289e62113086589e4214d2622a97a839b52fca9ec3185338(重取副本 127975 字节;副本不入库) |

### SRC-000034 · Statens museer för världskultur 年报 2023 — Sirén 档案数字化(p.38)

| 字段 | 值 |
|---|---|
| title | Årsredovisning 2023 — Statens museer för världskultur(Dnr 62/2023-1.2;3.5 数字发展章节 p.38) |
| creator | Statens museer för världskultur(SMVK) |
| source_type | S01 官方机构资料 / 年度报告 |
| source_category | S01(官方机构资料) |
| publication_date | 年报年度 2023(出版年未在文件首页核实) |
| language | sv |
| identifier | Dnr 62/2023-1.2;PDF 共 82 页 |
| url | https://www.varldskulturmuseerna.se/siteassets/pdf/arsredovisning_statens_museer_for_varldskultur_2023-accessible_ua35.pdf |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| rights | © Statens museer för världskultur;引用注明来源 |
| reliability_notes | 机构年报对自身档案数字化工作的陈述(p.38):此前未知的 Sirén 1929–1930 年日本/中国之行照片册;Sirén 档案材料(主要为著作原始手稿)经外部数字化并通过 Carlotta 公开。证实「摄影与研究档案存于 SMVK」;书信等文书未提及。 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:1841f21992e869d01937474ba74ed044f8bd4b9166259fcdffc43c1c26edcca5(重取副本 2755374 字节;副本不入库) |

### SRC-000035 · 李学通著作目录 — 中国社会科学院大学历史学院师资页

| 字段 | 值 |
|---|---|
| title | 李学通 — 中国社会科学院大学历史学院师资页(含著作目录) |
| creator | 中国社会科学院大学历史学院 |
| source_type | S01 官方机构资料 / 高校教师著作目录 |
| source_category | S01(官方机构资料) |
| publication_date | 2024-02-22 |
| language | zh |
| url | https://history.ucass.edu.cn/info/1248/4228.htm |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 作者所在学院的官方著作目录,第 55 项著录「《履约与权变：安特生、翁文灏在仰韶文化研究中的互动》,《考古》2024 年第 2 期」,与 CNKI 题录(SRC-000033)互证题名;仅用于著录核对,不作事实证据。 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:d04219070ae49e10597d1500f1f0de39e70c52772a91f1fb60d3c1093b3bd265(重取副本 87838 字节;副本不入库) |

### SRC-000036 · 瑞典东印度公司档案 — 主题索引与「opium」词条页(哥德堡大学图书馆)

| 字段 | 值 |
|---|---|
| title | Svenska Ostindiska Kompaniets Arkiv — 主题索引「Varor och proviant」及 opium 词条 / 关联文档 H 22:9 |
| creator | Göteborgs universitetsbibliotek, GU / GRIDH(Svenska Ostindiska Kompaniets Arkiv 平台) |
| source_type | S01 官方机构资料 / 数字化档案平台的索引与词条页(索引背后为 E1 档案) |
| source_category | S01(官方机构资料) |
| publication_date | 平台无日期(档案文档 H 22:9 为 1800-talets början) |
| language | sv |
| identifier | 词条 opium(URL item/8208);关联文档 Arkivnummer H 22:9(item/3807),共 20 页(pp.15–20 空白) |
| url | https://ostindiska.ub.gu.se/item/8208 |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3**(索引/词条页;所指向的手写档案本身为 E1,正文未录入为引文) |
| reliability_notes | 用于 CLM-000109 的定向检索:主题索引(amnen)中 opium 词条仅一处;词条页 8208 载「"opium" nämns i följande dokument: Relation beträffande handeln på Batavia, Isle de France och Kanton (p. 2)」;该文档(item/3807)主题标签含「opium (s. 2)」「Bengalen (s. 2, 11)」「Holländska ostindiska kompaniet (s. 1–6)」「te (s. 14)」「Brittiska ostindiska kompaniet (s. 14)」——唯一鸦片记载处于荷兰公司/巴达维亚语境。**注意**:「索引无瑞典航次鸦片记载」不等于「公司未涉鸦片」;私商渠道、未数字化部分与第四/五次特许期(1786–1813)不在该索引覆盖内 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:b6c96c4a4e1ee27608552c2f28b740da876efb594fcc26bde11f3268ad6bc907(重取副本 12406 字节;副本不入库) |

### SRC-000037 · 项目教学大纲 Programme syllabus, HKH2M(乌普萨拉大学)

| 字段 | 值 |
|---|---|
| title | Programme syllabus for Master's Programme in Cultural Heritage and Sustainability, code HKH2M |
| creator | Uppsala University, Faculty Board of Arts |
| source_type | S01 官方机构资料 / 教学大纲(规范性文件) |
| source_category | S01(官方机构资料) |
| publication_date | 2022-08-30(Faculty Board of Arts 定稿;注册号 HISTFILFAK 2022/47) |
| language | en |
| identifier | Code HKH2M;Registration number HISTFILFAK 2022/47;Responsible faculty: Faculty of Arts |
| url | https://www.uu.se/en/study/programme-syllabus?query=1981 |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 项目结构与学分的权威来源:两年制;必修课 15 学分、选修 60 学分、论文 45 学分;第一年可先获 60 学分一年制硕士;学位为「in conservation」(一年或两年制,60/120 学分);目标与学习成果全文见页(含「为博士学习取得先修条件」)。**注意**:项目主页(CLM-000010)称学位为 Master of Arts with Conservation as main field,本大纲称「in conservation」——两种表述并存,引用时注明出处 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:759a983cc8959c26…(重取副本 118087 字节;副本不入库) |

### SRC-000038 · 学院学生页:Archaeology, Ancient History and Conservation(乌普萨拉大学)

| 字段 | 值 |
|---|---|
| title | Student at the Department of Archaeology, Ancient History and Conservation |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 学院学生信息页 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://www.uu.se/en/students/department/archaeology-ancient-history-and-conservation |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 学院双校区(Uppsala Engelska parken + Visby Campus Gotland)与部分课程视频连授的出处;含学院层面 AI 使用与考试政策链接(供学术诚信参考) |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:e91fbb5a18679016…(重取副本 117214 字节;副本不入库) |

### SRC-000039 · 学院外部主页:Archaeology, Ancient History and Conservation(乌普萨拉大学)

| 字段 | 值 |
|---|---|
| title | Department of Archaeology, Ancient History and Conservation(external home) |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 学院主页 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://www.uu.se/en/department/archaeology-ancient-history-and-conservation |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 学院主页;含研究、会议(2027 年会议征稿节点)、新闻(2026-11-30「Anima」考古基础设施获资助)与子页导航;保护学(kulturvård)社交账号即此学院学科 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:e5bd9bd3fb79ab80…(重取副本 122004 字节;副本不入库) |

### SRC-000040 · 学院博士培养页:Postgraduate training(乌普萨拉大学)

| 字段 | 值 |
|---|---|
| title | Postgraduate training — Department of Archaeology, Ancient History and Conservation |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 博士培养说明页 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://www.uu.se/en/department/archaeology-ancient-history-and-conservation/study/postgraduate-training |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 博士延伸的权威来源:博士四年全职(兼读可延长);论文为专著或同行评审论文集;主+副导师与个人学习计划(ISP);四年雇佣合同;不接受直接申请,三条录取路径(学院发布职位 / 私人基金会奖学金如 Berit Wallenberg / 研究项目内设职位);四个博士项目含 Conservation;免学费仅限北欧/EU。页面附三个学科总纲 PDF(考古、古典考古与古代史、保护学 K-vård) |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:61cdd0d8285d8227…(重取副本 117471 字节;副本不入库) |

### SRC-000041 · General Study Syllabus for Doctoral Education in Conservation(2026,PDF)

| 字段 | 值 |
|---|---|
| title | General Study Syllabus for Doctoral (Third-Cycle) Education in Conservation, HISTFILFAK 2026/22 |
| creator | Uppsala University, Faculty Board of Arts |
| source_type | S01 官方机构资料 / 博士培养总纲(规范性文件) |
| source_category | S01(官方机构资料) |
| publication_date | 2026-08-25 通过,2026-09-01 生效 |
| language | en(PDF,10 页) |
| identifier | HISTFILFAK 2026/22 |
| url | https://www.uu.se/download/18.1b0ee2111a0421f9ee41a190/1791882452653/ASP%20K-v%C3%A5rd%20ENG%20260901.pdf |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3**(对博士项目内容而言为规定性原文) |
| reliability_notes | 保护学博士培养的现行总纲(2026-09-01 起):博士学位的成果要求按《高等教育条例》附件 2 全文列举;入学需满足一般与特殊条件;特殊条件 = 「Conservation 或同等的二阶学位」(即本项目学位直接满足);通过学位论文 + 课程 + 研讨 + 参与学术共同体达成 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:6029f6ebd83beee0…(重取副本 315518 字节;副本不入库) |

### SRC-000042 · On Campus Gotland in Visby(乌普萨拉大学学院页)

| 字段 | 值 |
|---|---|
| title | On Campus Gotland in Visby — Department of Archaeology, Ancient History and Conservation |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 校区介绍页 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://www.uu.se/en/department/archaeology-ancient-history-and-conservation/about/on-campus-gotland-in-visby |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | Campus Gotland 环境的权威来源:位于 Visby 市中心海滨;中世纪老城为 UNESCO 世界遗产;哥特兰古代遗迹密度为瑞典各县两倍(墓葬/聚落、青铜时代大丘、铁器时代石屋基、90+ 中世纪教堂、200 中世纪石屋、维京银窖);学生社团 Rindi 与考古社团 Gotark |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:a5c341ee0039b608…(重取副本 107980 字节;副本不入库) |

### SRC-000043 · Forskningsprojekt kulturvård(乌普萨拉大学,瑞典文)

| 字段 | 值 |
|---|---|
| title | Forskningsprojekt kulturvård — Institutionen för arkeologi, antik historia och kulturvård |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 学科研究项目页 |
| source_category | S01(官方机构资料) |
| language | sv |
| url | https://www.uu.se/institution/arkeologi-antik-historia-och-kulturvard/forskning/forskningsprojekt/forskningsprojekt-kulturvard |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 保护学(kulturvård)研究方向的权威来源:跨学科成熟研究领域,覆盖物质与非物质遗产;研究方向 = 「Hållbar förvaltning av kulturarv(文化遗产的可持续管理)」;最大外部资助方 = 瑞典能源署、瑞典研究理事会与欧盟委员会;项目含 CLIC(circular models for adaptive reuse)、教堂温和供暖方法、气候控制与影响评估新方法、NGS(Next Generation Solutions for sustainable heritage)、Forskarskola Campus Gotland;与教会供暖/中世纪教堂石灰砂浆长期管理等的合作方法;页面亦列该学科近年出版物(含 Mattias Legnér 2023–2024 多篇) |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:347b52a3db6b890f…(重取副本 135453 字节;副本不入库) |

### SRC-000044 · Master's programmes(乌普萨拉大学学院页)

| 字段 | 值 |
|---|---|
| title | Master's programmes — Department of Archaeology, Ancient History and Conservation |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 硕士项目列表页 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://www.uu.se/en/department/archaeology-ancient-history-and-conservation/study/masters-programmes- |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 学院硕士项目共五个:考古学;古典考古与古代史;埃及学;全球环境史;文化遗产与可持续性(本项目)——其中本项目与全球环境史设于 Visby(括号标注) |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:f8dd1d9cfe4e1e89…(重取副本 111240 字节;副本不入库) |

### SRC-000045 · Vår organisation(乌普萨拉大学学院治理结构页,瑞典文)

| 字段 | 值 |
|---|---|
| title | Vår organisation — Institutionen för arkeologi, antik historia och kulturvård |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 学院治理结构页 |
| source_category | S01(官方机构资料) |
| language | sv |
| url | https://www.uu.se/institution/arkeologi-antik-historia-och-kulturvard/om-oss/var-organisation |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 学院治理:由院长任命的 prefekt 任期三年,任学院董事会主席;董事会含各学科代表、技术/行政人员与学生代表;副 prefekt;领导组;三级 studierektorer(本科/硕士/博士各一名);教师会议(lärarkollegier)讨论课程设置 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:d9dd62e5619a7a10…(重取副本 97220 字节;副本不入库) |

### SRC-000046 · 研究项目 CLIC(乌普萨拉大学,瑞典文)

| 字段 | 值 |
|---|---|
| title | Forskningsprojekt CLIC — Institutionen för arkeologi, antik historia och kulturvård |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 研究项目页 |
| source_category | S01(官方机构资料) |
| language | sv |
| url | https://www.uu.se/institution/arkeologi-antik-historia-och-kulturvard/forskning/forskningsprojekt/forskningsprojekt-kulturvard/clic |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 项目简介极简(实质内容在项目外部网站);仅证明学院页面设有 CLIC 条目 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:0c2dec638d547ea7…(重取副本 106355 字节;副本不入库) |

### SRC-000047 · SuHRF — Sustainable Heritage Research Forum(乌普萨拉大学,瑞典文)

| 字段 | 值 |
|---|---|
| title | Sustainable Heritage Research Forum(SuHRF) |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 研究论坛页 |
| source_category | S01(官方机构资料) |
| language | sv |
| url | https://www.uu.se/institution/arkeologi-antik-historia-och-kulturvard/forskning/forskningsprojekt/forskningsprojekt-kulturvard/sustainable-heritage-research-forum---suhrf |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | SuHRF 是保护学领域跨学科研究与协作的发起/建设平台,专注可持续发展;由 Campus Gotland 规划委员会(Planeringsrådet för Campus Gotland)资助——与本项目同校区的研究生态入口 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:a8c8b7203254643f…(重取副本 107006 字节;副本不入库) |

### SRC-000048 · PhD Programmes Guidelines(乌普萨拉大学学院博士项目手册,PDF)

| 字段 | 值 |
|---|---|
| title | PhD Programmes Guidelines — Department of Archaeology, Ancient History, and Conservation(ARKEOLOGI 2023/15) |
| creator | Uppsala University |
| source_type | S01 官方机构资料 / 博士项目手册(规范性文件) |
| source_category | S01(官方机构资料) |
| publication_date | 2019-08-21 通过,2025-10-13 最近修订 |
| language | en(PDF,31 页) |
| url | https://www.uu.se/download/18.7053f98819c47c3fdfa4b23c/1771920327354/AAHK%20PhD%20Programmes%20Guidelines%202025-10-13.pdf |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 学院四个博士项目的手册:目标、结构(指导、专著/论文集、ISP、两年注册与活动报告、博士课程必修/选修、延期、休假)、论文与答辩程序;细节待精读 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:2d2ae1dde45a6faf…(重取副本 464211 字节;副本不入库) |

### SRC-000049 · Doctoral Studies, Department of Conservation(哥德堡大学)

| 字段 | 值 |
|---|---|
| title | Doctoral Studies — Department of Conservation, University of Gothenburg |
| creator | University of Gothenburg |
| source_type | S01 官方机构资料 / 博士培养页 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://www.gu.se/en/conservation/doctoral-studies |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 瑞典第二保护学博士点(本项目之外的国内选项):博士论文题目覆盖文化遗产物件保护、工艺科学(craft sciences)、建成环境与景观;面向保护学或相关领域学位者;毕业面向学界内外就业 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:3559e43ff0722eeb…(重取副本 46085 字节;副本不入库) |

### SRC-000050 · Postgraduate research — Department of Archaeology, University of York

| 字段 | 值 |
|---|---|
| title | Postgraduate research — Department of Archaeology, University of York |
| creator | University of York |
| source_type | S01 官方机构资料 / 研究生(含研究型学位)页 |
| source_category | S01(官方机构资料) |
| language | en |
| url | https://www.york.ac.uk/archaeology/study/postgraduate-research/ |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 英国考古学研究生环境示例:与系内及跨校、国际机构合作;部分课程支持远程学习;具体学位与奖学金页待深挖 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:df27c48e6452e706…(重取副本 48009 字节;副本不入库) |

### SRC-000051 · 北京大学考古文博学院(学院主页)

| 字段 | 值 |
|---|---|
| title | 北京大学考古文博学院 — 学院主页(研究生专业、师资、博士后) |
| creator | 北京大学考古文博学院 |
| source_type | S01 官方机构资料 / 学院主页 |
| source_category | S01(官方机构资料) |
| language | zh |
| url | https://archaeology.pku.edu.cn/ |
| access_status | 开放 · access_date 2026-12-29 · evidence_level **E3** |
| reliability_notes | 中国博士环境示例:考古学专业创建于 1922 年,师资以 16 名教授、10 名副教授为骨干,招收本硕博并有博士后流动站;文物与博物馆学专业 1988 年创办;学院页设研究生教学、研究生招生、博士后栏目 |
| last_checked_at | 2026-12-29(直接重取,HTTP 200) |
| file_checksum | sha256:06f05a1ffcde87df…(重取副本 96021 字节;副本不入库) |
