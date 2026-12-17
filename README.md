# 杨镇蔚 · 个人网站（工业蓝图）

单页静态个人网站：一个 `index.html`（内联 CSS / JS）+ `assets/` + `fonts/`，无外部依赖、可离线打开、无需构建。整目录上传任意静态托管即可上线（GitHub Pages / Gitee Pages / 对象存储 / Nginx 等），`index.html` 即首页。

## 怎么看

- 直接用浏览器打开 `index.html`；或
- 本地服务器：

  ```bash
  python -m http.server 8123 --directory D:/Personal/website
  ```

  然后访问 `http://127.0.0.1:8123/`。

## 页面结构

| 区块 | 锚点 | 内容 |
| --- | --- | --- |
| 首屏 | `#top` | 主张「把玩法，稳稳落地。」+ 可点击的 N×N 网格「能力布局图」（6 个模块跳转到各板块）+ 技能滚动字幕条 |
| 01 概览 | `#profile` | 自述、工作原则、个人档案 FILE、SYS/READOUT 关键读数（2 款商业项目 / 2 年 8 个月 / 10+ 独立项目 / 1 项开源合并） |
| 02 技能 | `#skills` | 四个模块：服务端开发、架构与玩法、引擎与跨端、AI 工程化 |
| 03 工作经历 | `#exp` | 成都多益网络（2021.10 — 2024.06）：3D 生存建造大世界、ARPG 手游《绯梦契约》；以及 2024.06 — 至今 独立开发与开源 |
| 04 个人项目 | `#projects` | 终末地同人工厂 × AVG（含剧情编辑器、溢彩画复刻两张图版）；并排两张「应用/数字作品」大卡：飞鸟 Asuka、00Q 指针（均带截图）；AVG Demo、C++ 小游戏、教育；另有开源贡献条 `#oss`（MXU PR #376） |
| 05 工作方法 | `#method` | AI 时代三条方法论：环境适配 / 模型评估与切换 / 人机协同，各附案例 |
| 06 联系 | `#contact` | 邮箱、电话（一键复制）、GitHub、简历 PDF 下载 |

## 目录结构

```
website/
├── index.html              整站（HTML + 内联 CSS/JS）
├── README.md               本说明
├── assets/
│   ├── endfield-factory.jpg   终末地同人工厂实机截图
│   ├── story-editor.png       WYSIWYG 剧情编辑器截图
│   ├── floor-flood.jpg        UE5《鸣潮》「溢彩画」复刻截图
│   ├── asuka-main.png         飞鸟 Asuka 表情包管理器主窗口截图
│   ├── cursor-scheme.png      00Q 全刃式鼠标指针套装 · 15 槽方案总表
│   └── resume.pdf             简历 PDF（2026.12）
├── fonts/
│   ├── NotoSansSC-var.woff2   思源黑体（按页面用字子集化，100–900 可变字重）
│   ├── chakra-400/500/600/700.woff2   Chakra Petch（拉丁标题 / 数字）
│   ├── jbmono-400/500/700.woff2       JetBrains Mono（等宽标注）
│   └── LICENSE.txt            字体的 SIL OFL 1.1 许可与版权声明
└── tools/
    └── subset_fonts.py     中文字体子集化脚本（改文案后重跑）
```

## 如何修改

1. **改文字**：直接编辑 `index.html`，所有文案都在 HTML 里。顶部 `<style>` 的 `:root{...}` 是配色与字体变量——想换主题色只改这里：
   - `--ink #13150E` 底色　`--panel #1A1D12` 面板　`--paper #ECE8D6` 文字
   - `--amber #F6C744` 主强调（琥珀黄）　`--teal #62DFC8` 次强调　`--rust #FF6B4A` 点缀
2. **改完文案后重跑字体子集**，把新增汉字补进中文字体：

   ```bash
   pip install fonttools brotli
   python tools/subset_fonts.py
   ```

   首次运行会联网下载思源黑体变量字体（约 18 MB）与拉丁字体到 `tools/.font-cache/`（之后可离线运行；该缓存已清理，不影响网站本身）。若改文案后没有重跑，新增字符会退回系统字体显示，不影响可读性，只是观感略有差异。
3. **换图片**：替换 `assets/` 下的同名文件即可。`endfield-factory.jpg` / `story-editor.png` / `floor-flood.jpg` 来自面试 PPT（约 1024×511）；`asuka-main.png` 取自 OICQStickerManager 仓库 `docs/images/main-window.png`；`cursor-scheme.png` 取自 gundam-cursor-00Q-full-saber 仓库 `preview/_scheme.png`（均为 1024 宽压缩版）。有更高清的图时同名替换即可；简历 PDF 同名替换 `resume.pdf`。
4. **上线**：把整个 `website/` 文件夹上传到任意静态托管，无需服务器逻辑与构建步骤。
5. 页头含 Open Graph 标题/描述与 JSON-LD（Person）结构化数据；如要改站点标题，搜索 `<title>` 即可。

## 内容口径（请勿改回）

- **只放公开信息**：姓名、电话、邮箱、GitHub、求职意向、教育经历、工作经历、项目与开源、成都坐标。
- **求职城市**：写「期望城市：成都 / 上海 / 广州」，只保留「坐标 成都」这类中性事实；**不写**「已置业定居」「稳定性高」「成都新房装修 / 安家」等对外地求职不利或暗示已在外地安家的表述。
- **经历空隙（2024.06 — 至今）**：按对外口径的中性表述——「阶段性休整，首年处理家庭与个人事务，之后保持技术学习与独立开发」。
- **年限**：正文写「近三年」，关键读数写精确的「2 年 8 个月（2021.10 — 2024.06）」。
- **刻意未放入**：`个人经历.md` 末尾「求职备忘」（薪资、延毕真实原因、离职真实原因等）以及《个人游戏服务端核心能力一览》自评表。

## 技术细节

- 纯静态单文件；JS 仅做渐进增强（滚动显现、导航高亮、邮箱/电话复制提示、字幕条循环、能力布局图传送带动画），禁用 JS 后内容与链接依然完整可用。
- 字体全部本地化并子集化（页面只内嵌实际用到的约 840 个字符，思源黑体子集约 230 KB）；拉丁字体为 Chakra Petch、JetBrains Mono，均 SIL OFL 1.1，见 `fonts/LICENSE.txt`。
- 响应式：按 390px 手机宽度实测，无横向溢出；键盘可操作、焦点可见；`prefers-reduced-motion` 下关闭动画与传送带运动；图片有 `alt`，SVG 有 `aria-label`。
- 视觉语言：深色网格底 + 琥珀黄，致敬基建类游戏的 90° 俯视 N×N 网格、设施模块、传送带与 HUD 标注。