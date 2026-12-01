# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

[English](README.en.md) | 简体中文 | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

一个给编程助手用的 UI/UX 设计技能。先看参考、选风格，再把需求做成 HTML + Tailwind 原型，打开浏览器就能查看。

[猫哥Flutter视频学习站](https://ducafecat.com/)

[Flutter插件站](https://flutter.ducafecat.com/)

## Skills

| skills 名称   | 说明                       |
| ------------- | -------------------------- |
| design-ui-ux  | 绘制设计稿                 |
| design-styles | 设计稿标注、样式、组件文档 |

## 安装

在项目目录中运行：

```bash
npx skills add ducafecat/design-ui-ux
```

## 使用流程

### 1、查找设计参考

说清楚要做什么、给谁用、需要哪些页面。如果已有产品需求文档（PRD），可以直接附上路径：

```text
$design-ui-ux 设计一个 小红书APP 移动端界面

参考
docs/prd.md
```

![搜索到的设计参考](images/1795618228981.png)

![参考选型预览](images/1796079323447.png)

### 2、选择设计方向

打开 design/preview.html

![选择设计方向](images/1796079456735.png)

挑一个喜欢的参考。都不合适就让它再找一批：

提示词

```text
1
```

### 3、视觉风格

![视觉风格](images/1796079615482.png)

我这里让全部设计一个首页，横向选择。

提示词

```
1~15 全部做个首页横向比较
```

![首页横向比较](images/1796079669170.png)

打开 design/homepage-comparison.html

![发现首页风格对比](images/1796079761356.png)

选择你要的风格

提示词

```
2
```

![采用哪套配色](images/1796080505795.png)

提示词

```
5
```

### 4、生成设计稿

选择交互动效

![选择交互动效](images/1796080629993.png)

提示词

```
按推荐直接制作
```

![直接制作](images/1796080673142.png)

打开 design/index.html

![设计稿](images/1796080739909.png)

### 5、导出设计说明

提示词

```
$design-styles
```

输出文件

| 文件                              | 说明                               |
| --------------------------------- | ---------------------------------- |
| design/screen.html                | 带标注的平铺设计                   |
| design-styles/annotation-notes.md | 标注整理                           |
| design-styles/style-spec.html     | 颜色、字体、圆角、边距、边框等等   |
| design-styles/component-spec.html | 按钮、文字、输入框、表单、卡片等等 |

平铺设计稿

打开 design/screen.html

![平铺设计稿](images/1796081243506.png)

样式说明

打开 design-styles/style-spec.html

![样式说明](images/1796081277034.png)

组件说明

打开 design-styles/component-spec.html

![组件说明](images/1796081299324.png)

## 环境要求

- **安装：** Node.js 22.20 或更高版本，以及 npm / npx。查看成品 HTML 不需要 Node.js。
- **本地检索：** Python 3，无需额外安装包。没有 Python 也能按设计规范制作页面，只是不能检索本地数据。
- **浏览器：** 需要支持截图和本地 HTML 预览。默认使用 Ego Lite，先单独配置 `ego-browser` 技能；其他浏览器的用法见技能说明。
- **Tailwind：** 制作时需要编译样式。交付前完成编译，成品 HTML 应能直接打开，无需 Node.js、CDN 或现场构建。

## 反馈与许可

遇到问题，可以在 [GitHub Issues](https://github.com/ducafecat/design-ui-ux/issues) 中附上复现步骤。敏感问题按 [SECURITY.md](SECURITY.md) 私下报告。参与改进请看 [CONTRIBUTING.md](CONTRIBUTING.md)，更新记录见 [CHANGELOG.md](CHANGELOG.md)。

本项目采用 [MIT 许可证](LICENSE)。第三方代码、数据、字体、图片及其他素材仍遵循各自的许可条款。上游署名与来源记录见 [NOTICE.md](NOTICE.md)。
