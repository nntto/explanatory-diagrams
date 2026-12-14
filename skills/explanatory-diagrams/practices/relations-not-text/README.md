# 配置から何が読み取れるか

順序、依存関係、共通点など、図にすることで読み取りやすくなる関係を考える。短いラベルでも、すべて順番に読まないと関係が分からなければ、読み手に組み立てを任せたままである。

たとえば二つの処理が並行して動くとき、処理名や接続先には正確な名前が要る。並行すること自体は、どこで分岐し、どこで合流するかが見えれば伝わる。図にするかを選べる場面で、短い文章や表から同じ答えがすぐ得られるなら、それで十分なこともある。

## サンプル

題材はサンプル用に作成した架空のものである。

![注文確定の処理を、左は文を箱に入れて、右は要素と関係で示した図。右では、注文 API が在庫 API と決済 API を並行して呼び、両方が注文 DB に書く](relations-not-text.drawio.svg)

注文確定の処理を、左は文章を箱に並べた形、右は要素と関係で表した形で比較した。左は箇条書きを読むのと変わらないが、右は注文 API から 2 つの API への分岐と注文 DB への合流が形だけでひと目で分かる。

## 根拠

- "Diagrammatic representations also typically display information that is only implicit in sentential representations" / "problem solving can proceed through a smooth traversal of the diagram, and may require very little search" — Larkin, J. H. & Simon, H. A. (1987). [Why a diagram is (sometimes) worth ten thousand words](https://doi.org/10.1111/j.1551-6708.1987.tb00863.x)（要旨：同じ情報でも、図は空間配置によって情報を整理するため探索の手間が減る）
