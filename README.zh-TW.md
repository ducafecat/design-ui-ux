# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

[English](README.en.md) | [简体中文](README.md) | 繁體中文 | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

一個給程式開發助手使用的 UI/UX 設計技能。先看參考、選風格，再將需求做成 HTML + Tailwind 原型，用瀏覽器開啟就能查看。

[貓哥 Flutter 影片學習站](https://ducafecat.com/)

[Flutter 套件站](https://flutter.ducafecat.com/)

## Skills

| 技能名稱 | 說明 |
| --- | --- |
| design-ui-ux | 繪製設計稿 |
| design-styles | 設計稿標註、樣式與元件文件 |

## 安裝

在專案目錄中執行：

```bash
npx skills add ducafecat/design-ui-ux
```

## 使用流程

### 1、尋找設計參考

說清楚要做什麼、給誰使用，以及需要哪些頁面。如果已有產品需求文件（PRD），可以直接附上路徑。

```text
$design-ui-ux 設計一個小紅書 App 的行動版介面

參考
docs/prd.md
```

![搜尋到的設計參考](images/1795618228981.png)

![參考選型預覽](images/1796079323447.png)

### 2、選擇設計方向

開啟 `design/preview.html`

![選擇設計方向](images/1796079456735.png)

挑一個喜歡的參考。如果都不合適，可以請它再找一批。

提示詞

```text
1
```

### 3、選擇視覺風格

![視覺風格](images/1796079615482.png)

這裡讓每種風格各做一個首頁，並排比較。

提示詞

```text
1～15 全部各做一個首頁，並排比較
```

![首頁並排比較](images/1796079669170.png)

開啟 `design/homepage-comparison.html`

![「發現」首頁風格比較](images/1796079761356.png)

選擇你想要的風格。

提示詞

```text
2
```

![選擇配色方案](images/1796080505795.png)

提示詞

```text
5
```

### 4、產生設計稿

選擇互動動畫。

![選擇互動動畫](images/1796080629993.png)

提示詞

```text
依照推薦設定直接製作
```

![直接製作](images/1796080673142.png)

開啟 `design/index.html`

![設計稿](images/1796080739909.png)

### 5、匯出設計說明

提示詞

```text
$design-styles
```

輸出檔案

| 檔案 | 說明 |
| --- | --- |
| `design/screen.html` | 含標註的設計稿總覽 |
| `design-styles/annotation-notes.md` | 設計標註筆記 |
| `design-styles/style-spec.html` | 顏色、字型、圓角、間距、邊框等 |
| `design-styles/component-spec.html` | 按鈕、文字、輸入欄位、表單、卡片等 |

設計稿總覽

開啟 `design/screen.html`

![設計稿總覽](images/1796081243506.png)

樣式說明

開啟 `design-styles/style-spec.html`

![樣式說明](images/1796081277034.png)

元件說明

開啟 `design-styles/component-spec.html`

![元件說明](images/1796081299324.png)

## 環境需求

- **安裝：** Node.js 22.20 或更新版本，以及 npm / npx。查看完成的 HTML 不需要 Node.js。
- **本機檢索：** Python 3，不需額外套件。沒有 Python 也能依設計規範製作頁面，只是無法搜尋本機資料。
- **瀏覽器：** 需要支援截圖和本機 HTML 預覽。預設使用 Ego Lite，請先另外設定 `ego-browser` 技能；其他瀏覽器的用法見技能說明。
- **Tailwind：** 製作時需要編譯樣式。交付前完成編譯，最終 HTML 應能直接開啟，無須 Node.js、CDN 或執行階段建置。

## 回饋與授權

提交改善前請閱讀 [CONTRIBUTING.md](CONTRIBUTING.md)，版本紀錄請見 [CHANGELOG.md](CHANGELOG.md)，敏感問題請見 [SECURITY.md](SECURITY.md)。可透過 [GitHub Issues](https://github.com/ducafecat/design-ui-ux/issues) 回報可重現的問題。

本專案採用 [MIT 授權條款](LICENSE)。第三方程式碼、資料、字型、圖片及其他素材仍適用各自的授權條款。上游署名與來源紀錄請見 [NOTICE.md](NOTICE.md)。
