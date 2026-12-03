# 結果を書く箱やマスは、そこだけを読んで意味が通るように書く

図の中で、何が起きるかやどうなるかを書く箱と表のマスは、図の経緯を知らない読み手がそこだけを読んでわかるように書く。意味を取るのに要る語（たとえば、どんなときに、誰が、何をして、どうなるか）は落とさない。ここで挙げた語の組は書き方の型ではなく、どの語が要るかは箱ごとに違う。チームの内側でしか通じない呼び方は、読み手が知っている言葉に言いかえる。読み手が知らないかもしれない略語には、意味を添える。

書き方の形は決めない。短い文で足りるなら、短いままでよい。「注文 API」のように要素の名前だけを書く箱は、名前のままでよい。

文言が収まらないときは、字数を削らずに箱を広げる。これは、[drawio-style.md](../../references/drawio-style.md) にある、情報を削ってまで図を小さく収めないという決まりに従う。広げても読める大きさに収まらないなら、図を分けるか本文に移す（[1 枚の図には主題を 1 つだけ載せる](../one-subject/README.md)）。

文にするのは箱やマスの中身だけである。どの結果がどこから出るかといった要素どうしの関係は、配置や線で示す（[図にするのは、文章より速く読み取れる関係があるときだけ](../relations-not-text/README.md)）。

図を作った本人は経緯を知っているため、削った断片や内側の呼び方でも読めてしまう。その結果、読み手に通じないところに気づきにくい。そのため、書き出した図を確認役に図だけで読ませて確かめる。やり方は [drawio-workflow.md](../../references/drawio-workflow.md) にある。

## サンプル

題材は、サンプルのために作った架空のもの。

![架空の通販サイトで注文を確定する処理の図を、上は結果の箱を削った断片で、下は同じ箱をそこだけで読める文で書いたもの。名前だけの箱と、結果がどこから出るかを示す線は、上と下で同じ。](self-contained-labels.drawio.svg)

上と下で同じ処理を書き分けた。下では、名前だけの箱と線はそのままにし、結果を書く箱だけを、そこだけで読める言葉にして広げている。

## 根拠

次の 2 つは Web ページについての基準で、ここでは同じ考え方を図の文言に当てはめている。支えるのは、略語や内側の言葉に意味を添えることである。要る語を落とさないことそのものを支える出典ではない。

- "A mechanism for identifying the expanded form or meaning of abbreviations is available." / "Some people, including those with cognitive disabilities, may not understand the shortened form of words." — W3C. [Understanding SC 3.1.4: Abbreviations](https://www.w3.org/WAI/WCAG22/Understanding/abbreviations.html)
- "Provide definitions for technical jargon and unusual terms." — W3C. [Understanding SC 3.1.3: Unusual Words](https://www.w3.org/WAI/WCAG22/Understanding/unusual-words.html)

## 既存のサンプルとの関係

[samples/](../../samples/README.md) には、マスを件数や記号だけで書いた図がある。結果を書く箱やマスの書き方は、サンプルよりこのプラクティスを優先する。
