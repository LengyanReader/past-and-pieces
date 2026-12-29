# site/ · Past & Pieces 本地阅读台

> 静态 HTML 阅读页面,由仓库内容自动生成(零外部依赖,离线可用)。

## 最快查看 · Quick view

- **直接双击** `site/index.html`(全部资源为相对路径,`file://` 即可用)
- 或启动本地服务(自动构建 + 打开浏览器):
  ```bash
  python site/serve.py
  # 自定义端口 / 不自动开浏览器 / 跳过构建
  python site/serve.py --port 9000 --no-open --no-build
  ```

## 包含的页面

| 页面 | 内容 |
|---|---|
| `index.html` | 首页仪表盘:统计数字 + 全部入口卡片 |
| `pages/*.html` | 文档页(由 Markdown 渲染,带侧栏目录、上一篇/下一篇):项目概览、中瑞遗产总览、论文方向、选课与学习计划、文献综述、类目体系、ER 模型、数据字典、登记模板、数据库说明、对话存档、对话原文、README |
| `registry.html` | 资料与主张库:按 主张 / 来源 / 实体 / 事件 / 研究问题 分类浏览 + 关键词搜索 |
| `graph.html` | 知识图谱:力导向布局,可拖拽、按实体类型筛选、搜索高亮、点击节点看关系与类目 |

## 更新机制 · Update

站点是**派生层**,不手改 HTML:

```
改 docs/*.md 或 sources-archives/registry/*.md 或 seed.yaml
  → cd data-infrastructure/database && python load.py && python export_graph.py
  → python site/build.py
```

`build.py` 读取:
- `docs/*.md`、`data-infrastructure/**/*.md`、`README.md` → 渲染为 `pages/*.html`
- `data-infrastructure/database/heritage.db` → `site/assets/data.js`(window.HP_DATA)
- `data-infrastructure/graph/{nodes,edges}.json` → 知识图谱

## 文件

```
site/
├── build.py          一键构建
├── serve.py          本地预览(可自动打开浏览器)
├── index.html        首页
├── registry.html     资料与主张库(JS 渲染)
├── graph.html        知识图谱(Canvas 力导向)
├── pages/            由 Markdown 生成的文档页
└── assets/
    ├── style.css     样式
    ├── data.js       数据(window.HP_DATA,由 build.py 生成,勿手改)
    ├── app.js        资料库交互
    └── graph.js      图谱交互
```

> 依赖:Python 3.12(`hy_py312`)、`markdown` 包。全部静态资源本地化(无 CDN、无网络请求;图谱与资料库数据已内嵌在 `data.js`)。

## 语言切换 · Language switch

- 每个页面右上角有 **中文 / EN** 切换按钮;选择保存在 `localStorage`(`hp_lang`),跨页面生效。
- 界面文案(导航、标题、摘要、统计标签、按钮、占位符、资料库/图谱的交互文本)全部随开关切换。
- 文档正文按源文档语言显示(部分为中英对读);页面顶部另配中英双语标题与摘要。
