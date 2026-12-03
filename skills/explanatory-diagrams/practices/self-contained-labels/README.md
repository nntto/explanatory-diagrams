# 振る舞いや結果を書く箱やマスは、そこだけを読んで意味が通る文にする

テストで確かめること、処理の結果、条件ごとの動きなど、振る舞いや結果を書く箱や表のマスは、図の経緯を知らない読み手がそこだけを読んでも意味が通る文にする。「誰が・何をすると → どうなる」の主語・操作・結果を省かない。

要素の名前だけを書く箱（「注文 API」「注文 DB」など）は、名前のままでよい。

チームの内部でしか通じない呼び方は使わず、読み手が知っている言葉に言い換える。読み手が知らないかもしれない略語は、言い換えるか意味を添える。HTTP のステータスコードのような記号を残すなら、その意味も書く。

文が長くなるときは、字数を削るのではなく、列の幅や行の高さを広げる。広げても読める大きさに収まらないなら、図に載せる要素が多すぎる。図を分けるか、本文に移す（[1 枚の図には主題を 1 つだけ載せる](../one-subject/README.md)）。

文にするのは箱やマスの中身だけにする。要素どうしの関係は、配置・行と列・線で示し、関係を文で説明した箱を並べない（[図にするのは、文章より速く読み取れる関係があるときだけ](../relations-not-text/README.md)）。

図を作った本人は経緯を知っているので、削った断片や内部の呼び方でも読めてしまい、読めない箇所に気づきにくい。そこで、書き出した図を、経緯を渡していないエージェントに図だけで読ませて確かめる。手順は [drawio-workflow.md](../../references/drawio-workflow.md) の「文言を、経緯を知らない読み手で確かめる」にある。

## サンプル

題材は、サンプルのために作った架空のもの。

![注文をキャンセルする機能のテストの表を、上はマスを削った断片で、下はマスを「誰が・何をすると → どうなる」の文で書いて列を広げて示した図](self-contained-labels.drawio.svg)

注文をキャンセルする機能について、テストがどの仕様をどの層で確かめているかの表を、上と下で同じ内容のまま書き分けた。上は列の幅に合わせて、「自注文」「200（前段込み）」「409（SHIPPED）」のような断片と内部の呼び方、「RLS」のような略語で書いた。下は、マスごとに主語・操作・結果を書き、ステータスコードにはその意味を添え、列の幅と行の高さを広げた。列を広げる前後を見比べられるように、2 つの表は左右ではなく上下に並べた。

## 根拠

次の出典は Web ページや文章についての基準で、ここではその考え方を図の文言に当てはめている。主語・操作・結果を省かないことを直接支える出典は、まだ挙げていない。

- "A mechanism for identifying the expanded form or meaning of abbreviations is available." / "Some people, including those with cognitive disabilities, may not understand the shortened form of words." — W3C. [Understanding SC 3.1.4: Abbreviations](https://www.w3.org/WAI/WCAG22/Understanding/abbreviations.html)（略語には、展開した形か意味を添える）
- "Provide definitions for technical jargon and unusual terms." — W3C. [Understanding SC 3.1.3: Unusual Words](https://www.w3.org/WAI/WCAG22/Understanding/unusual-words.html)（ある分野の中だけで通じる言葉には意味を添える。同じページは jargon を "words used in a particular way by people in a particular field" と定義している）
- "The first time you use an abbreviation on a page, explain it in full." — GOV.UK. [A to Z style guide](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/)（abbreviations, acronyms and initialisms の項。略語は、初めて使う所で意味を書く）
- "Limit the number of abbreviations you use in one document to no more than three, preferably two." — Digital.gov. [Plain language guide: Style](https://digital.gov/guides/plain-language/writing/style)（略語の数を絞る）

字数を削るより図を広げることは、[drawio-style.md](../../references/drawio-style.md) の「大きさ」にもとからある決まり（必要な情報を削ってまで、図を小さく収めない）を、文言に当てはめたものである。

## 既存のサンプルとの関係

[samples/](../../samples/README.md) の図には、マスを件数とステータスコードだけで書いたもの（[test-items-by-layer](../../samples/test-items-by-layer/test-items-by-layer.drawio.svg) など）がある。マスの書き方は、サンプルよりこのプラクティスを優先する。
