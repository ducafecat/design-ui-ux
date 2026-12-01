# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

[English](README.en.md) | [简体中文](README.md) | [繁體中文](README.zh-TW.md) | 日本語 | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

コーディング支援ツール向けの UI/UX デザインスキルです。参考例とスタイルを選び、要件を HTML + Tailwind のプロトタイプにまとめます。完成したファイルはブラウザーで開いて確認できます。

[猫哥の Flutter 動画講座](https://ducafecat.com/)

[Flutter パッケージ](https://flutter.ducafecat.com/)

## Skills

| スキル | 用途 |
| --- | --- |
| design-ui-ux | UI プロトタイプの作成 |
| design-styles | デザインへの注釈付けとスタイル・コンポーネントの文書化 |

## インストール

プロジェクトのフォルダーで実行します。

```bash
npx skills add ducafecat/design-ui-ux
```

## 使い方

### 1. デザインの参考例を探す

何を作るのか、誰が使うのか、どの画面が必要かを伝えます。製品要件書（PRD）があれば、そのパスも指定できます。

```text
$design-ui-ux 小紅書（Xiaohongshu）アプリのモバイルUIをデザインして

参考資料
docs/prd.md
```

![デザイン参考例の検索結果](images/1795618228981.png)

![参考例の選択プレビュー](images/1796079323447.png)

### 2. デザインの方向性を選ぶ

`design/preview.html`を開きます。

![デザインの方向性の選択](images/1796079456735.png)

気に入った参考例を選びます。合うものがなければ、別の候補を出すように頼みます。

プロンプト

```text
1
```

### 3. ビジュアルスタイルを選ぶ

![ビジュアルスタイル](images/1796079615482.png)

この例では、各スタイルでホーム画面を作り、横に並べて比較します。

プロンプト

```text
1〜15のすべての案でホーム画面を作り、横に並べて比較できるようにして
```

![ホーム画面の並列比較](images/1796079669170.png)

`design/homepage-comparison.html`を開きます。

![「発見」ホーム画面のスタイル比較](images/1796079761356.png)

使いたいスタイルを選びます。

プロンプト

```text
2
```

![カラーパレットの選択](images/1796080505795.png)

プロンプト

```text
5
```

### 4. プロトタイプを作成する

操作時のアニメーションを選びます。

![操作時のアニメーションの選択](images/1796080629993.png)

プロンプト

```text
推奨設定でそのまま作って
```

![プロトタイプの作成](images/1796080673142.png)

`design/index.html`を開きます。

![プロトタイプ](images/1796080739909.png)

### 5. デザイン資料を出力する

プロンプト

```text
$design-styles
```

出力ファイル

| ファイル | 内容 |
| --- | --- |
| `design/screen.html` | 画面を並べた注釈付きの一覧 |
| `design-styles/annotation-notes.md` | デザインの注釈をまとめたノート |
| `design-styles/style-spec.html` | 色、フォント、角丸、余白、枠線など |
| `design-styles/component-spec.html` | ボタン、テキスト、入力欄、フォーム、カードなど |

画面一覧

`design/screen.html`を開きます。

![画面一覧](images/1796081243506.png)

スタイルガイド

`design-styles/style-spec.html`を開きます。

![スタイルガイド](images/1796081277034.png)

コンポーネントの説明

`design-styles/component-spec.html`を開きます。

![コンポーネントの説明](images/1796081299324.png)

## 動作要件

- インストールには Node.js 22.20 以降と npm / npx が必要です。生成された HTML の表示に Node.js は不要です。
- ローカルデータ検索には Python 3 が必要です。外部パッケージは不要です。Python がなくてもデザイン指針に沿って作成できますが、ローカル検索は使えません。
- 参考の検索と画面確認には、スクリーンショットとローカル HTML のプレビューに対応したブラウザーが必要です。既定は Ego Lite で、`ego-browser` スキルを別途設定します。スキルの説明に従い、他のブラウザーも利用できます。
- 作成時には Tailwind のコンパイルが必要です。納品前にコンパイルし、最終 HTML を Node.js、CDN、実行時ビルドなしで開けるようにします。

## フィードバックとライセンス

改善を送る前に [CONTRIBUTING.md](CONTRIBUTING.md) をお読みください。変更履歴は [CHANGELOG.md](CHANGELOG.md)、機密性のある問題は [SECURITY.md](SECURITY.md) を参照してください。再現可能な問題は [GitHub Issues](https://github.com/ducafecat/design-ui-ux/issues) に報告できます。

このプロジェクトは [MIT ライセンス](LICENSE) で提供されます。第三者のコード、データ、フォント、画像などには、それぞれのライセンスが適用されます。上流プロジェクトのクレジットと出典は [NOTICE.md](NOTICE.md) を参照してください。
