# 行内ポータル（銀行向け・SharePoint 想定モックアップ）

`index.html` をブラウザで開くだけで動く 1 ファイルのモックです。SharePoint のコミュニケーションサイト（ハブサイト）で作ることを想定しています。

## 銀行向けに「おかたく」した点

- 配色はネイビー基調、差し色はゴールドと赤のみ。グラデーション・絵文字・丸いカードをやめ、罫線と表組み中心に
- 最上部に情報管理区分（行内限り）を常時表示
- ホームの主役を「通達・回覧」に。未確認通達・期限超過を目立たせ、「確認しました」ボタンで既読管理
- 本日の確認事項（未確認通達・承認待ち稟議・未受講の必須研修・有給残）を一行サマリーで表示
- 勘定系・情報系などのシステム稼働状況と計画停止をヘッダー直下に表示
- コンプライアンス（AML/CFT・反社照会・情報漏えい報告・内部通報窓口）、事務取扱要領、緊急時対応（BCP・強盗対応）を常設
- 検索は対象（規程・要領／通達／様式／行員）を選んで絞り込み

![preview](preview.png)

## 参考にした「いけてるポータル」の共通パターン

| パターン | 参考 | このモックでの実装 |
|---|---|---|
| 検索を目立たせる | ShortPoint の Homepage テンプレ群 | ヘッダーに対象選択つき検索、入力中にサジェスト |
| 用事を先に見せる | mrsharepoint「ニュースより“用事”が先」 | 本日の確認事項、よく参照される事務手続 |
| ハブ＋メガメニュー | EPC Group の hub-and-spoke パターン | 部署・制度をまとめたメガメニュー、部署サイトカード |
| パーソナライズ | Viva Connections のダッシュボードカード | 未確認通達・稟議・必須研修・有給残 |
| ニュース＋イベント | Microsoft Look Book「Standard communication」 | 部署別お知らせ、行事予定 |
| 全社アラート | 各社事例 | システム稼働状況・計画停止の常時表示 |
| モバイル対応 | 各記事 | レスポンシブ対応 |

参考:
- https://adoption.microsoft.com/en-us/sharepoint-look-book/standard-communication/
- https://www.mrsharepoint.com/best-sharepoint-intranet-examples/
- https://www.shortpoint.com/blog/sharepoint-intranet-examples
- https://www.epcgroup.net/blog/sharepoint-intranet-examples-2026

## SharePoint で作るときの対応表

| モックのセクション | SharePoint 標準の部品 |
|---|---|
| 情報管理区分バー | 秘密度ラベル（Microsoft Purview）＋ページ上部の背景色付きテキスト |
| グローバルナビ / メガメニュー | ハブサイト＋ナビゲーション「メガメニュー」スタイル |
| システム稼働状況 | Microsoft Lists（システム部が更新）＋リスト Web パーツ |
| 本日の確認事項 | Viva Connections ダッシュボード（Lists / Power Automate 連携のカード） |
| 通達・回覧（確認ボタン） | 通達用ドキュメントライブラリ＋「確認済」列、Power Automate で確認記録。Viva Connections の「必読」機能も候補 |
| 業務システム | クイックリンク Web パーツ（リスト表示＋アイコン） |
| お知らせ | ニュース Web パーツ（ハブ全体を集約、レイアウト「リスト」） |
| 行事予定 | イベント Web パーツ（コンパクト表示） |
| コンプライアンス / 事務手続 / 緊急時対応 | クイックリンク（リスト表示）→ 各部サイトのページ・規程ライブラリ |
| 研修・資格 | Viva Learning またはリスト Web パーツ |
| 問い合わせ先 | Microsoft Lists ＋ リスト Web パーツ |
