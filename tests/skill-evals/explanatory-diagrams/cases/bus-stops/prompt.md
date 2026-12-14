---
description: 架空のバス路線で、ダイヤ改正による変化と観光協会の要望への対応を説明する
tags: [comparison, diagram]
runs: 1
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, TodoWrite, Bash, Write, Edit]
expected_outcome: 快速が新たに停まる場所と曜日、要望がかなわなかった場所、普通と直行の停車場所を図から判断できる。対象外の祝日の運行を断定しない
---

input/ の資料から、バスの停車場所が春にどう変わり、観光協会の要望がどこまでかなったかを、路線を知らない人にも分かる図にして。図は out/ に置いて。
