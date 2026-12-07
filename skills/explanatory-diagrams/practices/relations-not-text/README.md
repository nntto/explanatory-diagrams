# 図にするのは、文章より速く読み取れる関係があるときだけ

図は、文章・箇条書き・表よりも速く読み取れる関係がある場合にのみ描く。描き始める前に、文章や箇条書き、表で書いても同じ速さで伝わるかを考え、変わらないなら図にしない。

文章を箱に入れて並べただけの図は、テキストで読むのと変わらず分かりやすくならない。箱の中に句点（`。`）のついた説明文や 2 文以上の要約が入っているなら文章カードの兆候であり、ラベルは短い名詞句・動詞句へ削る。説明文やメリット・デメリットを箱に詰めるのではなく、要素の包含（囲み）・配置・矢印・線の違いや、画面モック・シーケンス・紙面レイアウトなど実体の形として構造に落とし込む。設計案の比較や判断ポイントを示すときも、文章カードを並べるのではなく、どの境界・責務・矢印が変わるかを並べて見せる。配置や形によって何が読み取りやすくなるのかを説明できないなら、文章だけで伝える。

## サンプル

題材はサンプル用に作成した架空のものである。

![注文確定の処理を、左は文を箱に入れて、右は要素と関係で示した図。右では、注文 API が在庫 API と決済 API を並行して呼び、両方が注文 DB に書く](relations-not-text.drawio.svg)

注文確定の処理を、左は文章を箱に並べた形、右は要素と関係で表した形で比較した。左は箇条書きを読むのと変わらないが、右は注文 API から 2 つの API への分岐と注文 DB への合流が形だけでひと目で分かる。

## 根拠

- "Diagrammatic representations also typically display information that is only implicit in sentential representations" / "problem solving can proceed through a smooth traversal of the diagram, and may require very little search" — Larkin, J. H. & Simon, H. A. (1987). [Why a diagram is (sometimes) worth ten thousand words](https://doi.org/10.1111/j.1551-6708.1987.tb00863.x)（要旨：同じ情報でも、図は空間配置によって情報を整理するため探索の手間が減る）
