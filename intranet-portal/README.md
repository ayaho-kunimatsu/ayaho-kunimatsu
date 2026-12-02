# 社内ポータル（SharePoint 想定モックアップ）

`index.html` をブラウザで開くだけで動く 1 ファイルのモックです。SharePoint のコミュニケーションサイト（ハブサイト）で作ることを想定しています。

![preview](preview.png)

## 参考にした「いけてるポータル」の共通パターン

| パターン | 参考 | このモックでの実装 |
|---|---|---|
| 検索を主役にしたヒーロー | ShortPoint の Homepage テンプレ群 | 挨拶＋大きな検索バー＋人気キーワード、入力中にサジェスト |
| タスク起点ナビ（「〇〇したい」） | mrsharepoint「ニュースより“用事”が先」 | 「こんなときは？」セクション |
| ハブ＋メガメニュー | EPC Group の hub-and-spoke パターン | 部署・制度をまとめたメガメニュー、部署サイトカード |
| パーソナライズされたダッシュボード | Viva Connections のダッシュボードカード | 有給残・承認待ち・今日の予定 |
| ニュース＋イベント | Microsoft Look Book「Standard communication」 | カテゴリで絞れるニュース、イベント一覧 |
| 全社アラート | 各社事例 | 閉じられるメンテナンス告知バナー |
| モバイル対応 | 各記事（モバイルからのアクセスが約4割） | レスポンシブ対応、ダークモード切替つき |

参考:
- https://adoption.microsoft.com/en-us/sharepoint-look-book/standard-communication/
- https://www.mrsharepoint.com/best-sharepoint-intranet-examples/
- https://www.shortpoint.com/blog/sharepoint-intranet-examples
- https://www.epcgroup.net/blog/sharepoint-intranet-examples-2026

## SharePoint で作るときの対応表

| モックのセクション | SharePoint 標準の部品 |
|---|---|
| ハブナビ / メガメニュー | ハブサイト＋ナビゲーション「メガメニュー」スタイル |
| アラートバナー | ページ上部のテキスト Web パーツ（背景色付きセクション）または Viva Connections の通知 |
| ヒーロー＋検索 | Hero Web パーツ ＋ Microsoft Search（よく使う検索は「ブックマーク」で登録） |
| よく使うツール | クイックリンク Web パーツ（タイル表示） |
| マイダッシュボード | Viva Connections ダッシュボード（または Microsoft Lists＋Power Automate） |
| 社内ニュース | ニュース Web パーツ（ハブ全体のニュースを集約、レイアウト「トップストーリー」） |
| イベント | イベント Web パーツ |
| こんなときは？ | クイックリンク（ボタン表示）→ 各部署サイトの手順ページ |
| 新しい仲間 | ユーザー Web パーツ |
| 部署サイト | クイックリンク（カード）→ ハブに関連付けた各部署サイト |
| よくある質問 | Microsoft Lists ＋ リスト Web パーツ、またはページの折りたたみセクション |
