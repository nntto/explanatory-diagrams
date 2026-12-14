# 図解のプラクティス集

図を読みやすくするための作法を、根拠となる出典の引用とともにまとめる。色・線・サイズの規約は [references/drawio-style.md](../references/drawio-style.md) に、表現のバリエーションは [samples/README.md](../samples/README.md) にある。

## 一覧

| プラクティス | 要点 |
|---|---|
| [どの説明が何を指すか](direct-labels/README.md) | 個別の名前と、複数の箇所で共有できる記号の意味を区別する |
| [配置から何が読み取れるか](relations-not-text/README.md) | 説明を一つずつ読み解かなくても、処理の順序や依存関係が分かるか |
| [判断に必要な情報はどこまでか](one-subject/README.md) | 主題に関係のない情報を省いても、結論を左右する条件は残す |
| [どこが変わり、どこが目標に届いていないか](spatial-alignment/README.md) | 図書館の開館日を比べる例と、複数の画面から保存処理が変わる画面を見つける例 |
| [同じ情報でも、知りたいことによって読みやすい図は変わる](permission-axes/README.md) | 同じ削除権限について、文書から役割を調べる場合と、役割から文書を調べる場合を比べる |

## プラクティスを追加する

1 件につき 1 ディレクトリ `practices/<name>/` にまとめる。`README.md` に読み手の問い、作例（編集可能な `.drawio.svg`）とその読み方、根拠となる出典の引用を記載し、この一覧に加える。複数の図を比べる場合は、どの問いに対して何が読み取りやすいかを示す。[drawio-style.md](../references/drawio-style.md) と説明が食い違わないようにする。
