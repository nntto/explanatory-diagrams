# どの説明が何を指すか

読み手が要素や線の意味を調べるたびに図と凡例を往復せずに済むようにする。たとえば折れ線の端に系列名があれば、色を覚えておく必要がない。

一つの対象にだけ関係する注釈は、その近くに置くと対応が分かりやすい。同じ区別を何度も使う場合は、列見出しや凡例で意味を共有すると、各欄で繰り返さずに済む。ラベルが対象を隠すときは、注目する系列に絞る方法もある。

色が分からなくても必要な区別がつき、掲載時の大きさで文字が読めることが大切になる。[配色とコントラスト](../../references/drawio-style.md)も参照。標準記法の意味は保ち、読み手になじみのない記号は補う。

## サンプル

題材と数値はサンプル用に作成した架空のものである。

### 説明図

![確認メールの送信をキューに任せる変更を、左は凡例で、右は直接ラベルで示した図。右では「追加」「消した直接の送信」「応答の後で送る」を対象の横に書いている](direct-labels-diagram.drawio.svg)

確認メールの送信をキューへ移す変更を、左は凡例、右は直接ラベルで表現した。右では「追加」「消した直接の送信」「応答の後で送る」を対象の横に置いたため、凡例と図を行き来せずに読める。色と線種の区別は両方とも維持しつつ、右では文字でも同じ意味を補っている。

### チャート

![API ごとの応答時間 p95 の折れ線グラフを、左は凡例で、右は線の端の系列名で示した図。注文確定の p95 は 5 週目のキャッシュ追加で約 850ms から約 400ms に下がっている](direct-labels-chart.drawio.svg)

API ごとの応答時間 p95 を、左は凡例、右は線の端の系列名で表現した。右では注目してほしい「注文確定」だけを青の太字にし、他の系列名は補足用の文字色でそろえている。橙や薄い灰の線を同じ色で文字にすると白地とのコントラストが不足するため、色ではなく位置で対応づけている。

## 根拠

- "The more directly you can label data, the better." / "if you can label the lines directly (for example, at the ends of the lines), the graph will be much easier to read." / "In a bar graph with multiple sets of bars, you usually need a legend, but you can make it much easier to read by arranging the labels to match the arrangement of the bars." — Few, S. (2005). [*Effectively Communicating Numbers*](https://www.perceptualedge.com/articles/Whitepapers/Communicating_Numbers.pdf), p. 17
- "they require readers to look back and forth between the chart and the legend" / "when many elements are close together on a chart, it is tricky to direct label each of them without creating overlapping text." — data.europa.eu. [Direct labelling](https://data.europa.eu/apps/data-visualisation-guide/direct-labelling)
- "Check, and we cannot stress this enough, if these self-placed labels work in the mobile view." — Datawrapper Academy. [What to consider when creating line charts](https://www.datawrapper.de/academy/what-to-consider-when-creating-line-charts)
- "Place annotations as close as possible to the part of the chart they relate to." / "Make sure any essential information you include in annotations is also included in the main text or footnotes." — Office for National Statistics. [Annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations)
- "people learn more when related words and pictures are displayed spatially near one another" / "58 independent comparisons (n = 2426) produced an overall effect size of g = 0.63" — Schroeder & Cenkci (2018). [Spatial contiguity and spatial split-attention effects in multimedia learning environments: A meta-analysis](https://doi.org/10.1007/s10648-018-9435-9)
- "the integrated groups significantly outperformed the separated groups on transfer test score in Experiment 1(d = .80) and Experiment 2 (d = .73) but not in Experiment 3 (d = .35)" — Johnson & Mayer (2012). [An eye movement analysis of the spatial contiguity effect in multimedia learning](https://doi.org/10.1037/a0026923)（実験 3 の比較対象は "a legend below the diagrams"）
- "data-legend compatibility reduced the time needed to understand graphs" — Huestegge & Philipp (2011). [Effects of spatial compatibility on integration processes in graph comprehension](https://doi.org/10.3758/s13414-011-0155-1)
- "Color is not used as the only visual means of conveying information" / "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1" — W3C. [SC 1.4.1](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) / [SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
