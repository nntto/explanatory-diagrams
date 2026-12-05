# 比較する図は同じ項目の位置をそろえ、違いだけを際立たせる

変更前後や複数案を比べる図では、対応する層・役割・項目の座標をそろえ（左右比較なら同じ高さ、上下比較なら同じ横位置）、変わった箇所だけが視覚的な差として浮かび上がるようにする。片方にしか存在しない層や項目がある場合は、もう片方の同じ位置に細かい点線の空枠を置いて並びのずれを防ぐ。

また、比較の前後で変わらない共通の呼び出し元や、`N` 個の実装のうちすでに揃っている `N−1` 個は 1 つの枠へまとめる。同じ構造を何個も複製したり、比較の前後で要素の並び順を変えたりすると、読み手は「どこが同じで、どこが変わったのか」を 1 つずつ照合しなければならなくなる。

## サンプル

題材はサンプル用に作成した架空のものである。

![4 画面が共通フックを使い 1 画面だけ独自処理を持つ状態からの統一を、左は全画面を並べて位置もずらした例、右は共通の 4 画面を集約して段の高さをそろえた例で比較した図](spatial-alignment.drawio.svg)

5 つの管理画面のうち 1 画面だけ保存処理が独自実装だった状態から、全画面を共通フックへ揃える変更を比較した。左は 5 画面を個別に描いたうえ変更前後で段の高さがずれているため差分を探しにくいが、右は既存の 4 画面を集約し、「画面 → 保存フック → API」の段と空枠の高さをそろえたことで、解消された独自実装が一目で分かる。

## 根拠

- "Small multiples... enforce comparisons of changes, of the differences among objects, of the scope of alternatives. For a wide range of problems in data presentation, small multiples are the best design solution." / "Constancy of design puts the emphasis on changes in data, not changes in design frames." — Tufte, E. R. (1990). *Envisioning Information*, Graphics Press, pp. 67–79（要旨：比較図では枠組みと配置を一定に保つことで、設計の揺れではなく実質的な差分に注意を向けられる）
- "comparisons involve a process of structural alignment" / "alignable differences (differences linked to the common system) are more focal in comparisons than nonalignable differences" — Markman, A. B. & Gentner, D. (1993). [Structural alignment during similarity comparisons](https://doi.org/10.1006/cogp.1993.1011), *Cognitive Psychology*, 25(4), 431–467（要旨：人は共通の構造を対応づけることで比較を行い、同じ構造上の位置にある違いほど素早く正確に認識できる）
