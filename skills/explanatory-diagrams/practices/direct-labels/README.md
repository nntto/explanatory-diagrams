# 意味は対象のすぐ横に書き、凡例は共通の記法に使う

要素・線・グラフの系列が何を表すかは、対象のすぐ横に直接書く（直接ラベル）。目的は凡例をなくすことではなく、「どれが何か」を確かめるためだけに凡例と図を行き来する視線移動をなくすことである。

要素名・系列名・変更点・遷移条件が対象の横にあれば、図そのものだけで意味が通る。1 回しか出ない「青＝追加・橙＝削除」のような説明を上部の凡例バーに置くのではなく、追加・削除した要素の横に直接書く。一方で、層別テスト表のセル区分や ER 図の多重度記号のように同じ色・線種・記号を図中で何度も使う記法や、色の濃さ・大きさで表す量の尺度は、凡例にまとめたほうが読みやすい。凡例を置く場合は対象の近くに配置し、図中の並びと同じ順にする。

直接ラベルが重なったり対象を隠したりするのは、1 枚に要素を詰め込みすぎているサインである。ラベルを短くする、図を分割する、注目させたい要素だけに直接ラベルを付けて残りを凡例にまとめる、のいずれかを図に応じて選ぶ。PR 本文の表示幅（約 814px）に縮小されても読めることを条件とする。

UML・BPMN・ER のように記法が定まっている図では、記号本来の意味を変えない。読み手が知らない可能性がある記号だけを凡例で補足する。

ラベルの文字色は、背景とのコントラスト比が 4.5:1 以上になる色を使う。このスキルの配色では、primary の青（`#2154ce`、白地 6.5:1）、本文色（`#263238`、13.1:1）、補足色（`#64717d`、5.0:1）、暖色の強調文字色（`#9a3d00`、白地 6.4:1）は基準を満たすが、枠線用の secondary 橙（`#e86b10`、3.2:1）、灰（`#8a96a3`、3.0:1）、薄い灰（`#9aa5b1`、2.5:1）は満たさない。これら 3 色の線や枠に説明を添えるときは本文色・補足色（色文字が必要なら `#9a3d00`）で書き、配置や引き出し線で対応づける。

画像内のラベルはスクリーンリーダーに伝わらないことがあるため、図の要旨や重要な関係・変更点は本文や代替テキストにも書く。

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
