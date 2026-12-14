# どこが変わり、どこが目標に届いていないか

変化だけを取り上げると、以前から残っている課題を見落としやすい。逆に、以前の状態、今の状態、目標を別々に描くと、読み手が全項目を照合することになる。

## 春から、週末も全館で本を借りられるか

架空の市立図書館を例に、土日とも全館を開けるという目標と、春の開館日の変更を比べる。

![中央館に加え、港分館と桜分館も土日とも開館。丘分館は土曜に開くようになったが、日曜は今も休館。月曜は全館休館、火曜から金曜は全館開館。](library-hours.drawio.svg)

土曜日は全館で借りられる。日曜日は丘分館だけがまだ閉まっている。この一日は、変更したところだけを追っても見つからない。

### 何をまとめ、何を分けたか

どの館でも曜日を同じ順にたどれる。全館で共通する平日はまとめ、週末は館ごとの違いが見えるようにした。開館日が多い順に並べると、どの曜日に選択肢が少ないかも分かる。

開館と休館の二択なので、変わった日だけに矢印を添えれば、以前と今の両方を読み取れる。もし知りたいのが「何時まで借りられるか」なら、開館を示す ○ だけでは足りない。

## 保存処理が変わるのはどの画面か

![5 画面のうち返品受付だけが独自の保存処理から共通フックに変わる。左は画面を個別に示した図、右は同じ処理の 4 画面をまとめた図。](spatial-alignment.drawio.svg)

右の図では、保存処理が変わらない 4 画面をまとめた。変更前後で返品受付の位置が同じなので、この画面だけが独自処理から共通フックに切り替わると分かる。

## 根拠

- "Small multiples... enforce comparisons of changes, of the differences among objects, of the scope of alternatives. For a wide range of problems in data presentation, small multiples are the best design solution." / "Constancy of design puts the emphasis on changes in data, not changes in design frames." — Tufte, E. R. (1990). *Envisioning Information*, Graphics Press, pp. 67–79（要旨：比較図では枠組みと配置を一定に保つことで、設計の揺れではなく実質的な差分に注意を向けられる）
- "comparisons involve a process of structural alignment" / "alignable differences (differences linked to the common system) are more focal in comparisons than nonalignable differences" — Markman, A. B. & Gentner, D. (1993). [Structural alignment during similarity comparisons](https://doi.org/10.1006/cogp.1993.1011), *Cognitive Psychology*, 25(4), 431–467（要旨：人は共通の構造を対応づけることで比較を行い、同じ構造上の位置にある違いほど素早く正確に認識できる）
