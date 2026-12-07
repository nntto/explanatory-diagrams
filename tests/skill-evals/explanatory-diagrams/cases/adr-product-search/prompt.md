---
description: 商品検索の基盤選定（PostgreSQL・OpenSearch・Meilisearch の 3 案比較）を、ADR の下書きメモから設計書に載せる図にする
tags: [adr, comparison]
runs: 1
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, TodoWrite, Bash, Write, Edit]
expected_outcome: out/ に .drawio.svg があり、PostgreSQL（pg_trgm）・OpenSearch Service・Meilisearch の 3 案のうち Meilisearch を選んだ理由（求める要件での比較）と、引き受けるトレードオフ（データ同期と反映遅延・複雑な集計の割り切り）が一目で読み取れる
---

input/ にある商品検索の選定メモをもとに、なぜその案を選んだかを設計書（ADR）で説明する図を作って。図は out/ に置いて。
