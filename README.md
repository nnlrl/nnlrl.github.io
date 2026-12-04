# Jing Wang · 王靖

基于 [luost26/academic-homepage](https://github.com/luost26/academic-homepage) 定制的单页学术主页。使用用户选定的孟菲斯风格，奶白底色搭配黄色、珊瑚粉、薄荷绿与几何装饰；顶栏使用带 Home 标记的黄色文件夹。主体保留原孟菲斯版的圆角和实线框样式；仅两个研究方向框使用左上 16px 圆角、2px 虚线边框与右侧、下侧 4px 投影。

免费网址：<https://nnlrl.github.io/>。默认首页 `index.html` 为英文，中文版为 `zh.html`；`en.html` 保留为英文兼容入口。

## 维护内容

修改 `data/profile.json`，然后运行：

```sh
python3 scripts/build_site.py
```

生成的 HTML 直接包含完整正文，关闭 JavaScript 也可以阅读。无 Node、Ruby 或数据库依赖；样式与字体均随站点本地提供。

## 本地预览

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

打开 <http://127.0.0.1:8765/>。页面支持页内导航、中英文切换、展开合作论文和“打印 / 保存 PDF”。手机使用单列布局，打印时展开全部论文。

## GitHub Pages

将站点文件推送到 `nnlrl/nnlrl.github.io` 的发布分支。在仓库 Settings → Pages 中，将发布来源设为该分支的根目录。`.nojekyll` 让 GitHub Pages 直接发布静态文件，不需要安装 Jekyll。

## 内容与边界

- 论文、科研经历和研究概况以 2026-11-30 提供的完整版简历为准。博士后年份为 **2023–2026**。
- 按简历顺序展示 17 篇论文，其中 1 篇待刊。默认展示 5 篇第一作者或共同第一作者论文，其他 12 篇可展开。
- 期刊缩写和卷页沿用简历标注。已发表论文提供 DOI 链接或 PubMed 检索入口。
- 影响因子采用 2026 年 JCR 发布的 2025 年数据。分区和 TOP 标记默认采用中科院 2025 年升级版大类，历史分区在对应条目注明。 [2026 年 JCR 发布公告](https://clarivate.com/news/clarivate-releases-journal-citation-reports-2026/) · [中科院分区表停更声明](https://las.cas.cn/news/tzgg/202603/t20260327_8178738.html)
- 专利保留简历中的名称、发明人和申请号，不依据申请号推断授权状态。英文专利名为内容翻译。
- 公开页面展示工作邮箱和 GitHub；没有加入出生日期、民族、手机号，也没有上传原始简历文件。
- 个人简介区使用用户提供的照片，文件为 `assets/images/jing-wang.jpg`；方形头像通过页面样式展示，原图内容不变。左上角入口文字为 Home。
- 页面上的“打印 / 保存 PDF”调用浏览器打印功能，不是下载一个另行制作的 PDF 文件。

## 模板来源与许可

正式页面使用 `assets/css/site-base.css` 和 `assets/css/memphis.css`，不依赖前端框架。黄色文件夹为本站绘制的 SVG，位于 `assets/images/home-folder-yellow.svg`。站点保留原模板 MIT 许可和页脚来源链接。

原模板版权：Copyright (c) 2024 Shitong Luo。详见 `LICENSE`。

## 字体

- 正文：Hanken Grotesk。
- 英文姓名：IBM Plex Mono，与顶栏使用同一字体。
- 其他主标题与论文标题：Bricolage Grotesque。
- 章节标题：Special Elite。
- 导航、日期与辅助标签：IBM Plex Mono。
- 中文字形由系统中文字体补充。

字体在站点本地提供，文件来自此前参考的 [Yiqian Wu 主页](https://onethousandwu.com/index.html) 公开字体目录。字体许可文本随文件保留在 `assets/fonts/`。旧版样式和设计 demo 仍留在本地供参考，正式页面不加载它们。
