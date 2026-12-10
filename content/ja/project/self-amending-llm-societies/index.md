---
title: "自己修正するLLM社会とルールづくり"
summary: "自分たちのルールを投票で書き換える LLM エージェントの人工社会を、集団の適応を調べる実験場として使っています。"
tags: ["LLM agents", "Collective decision-making", "Rule-making"]
date: "2026-12-04"
weight: 2
external_link: ""
image:
  caption: ""
  focal_point: "Smart"
  preview_only: false
---

人間の社会は、自分たちが従うルールそのものを変えていきます。このプロジェクトでは、ルールの変更自体が集団の決定にゆだねられる自己修正ゲーム Nomic を LLM エージェントに遊ばせ、人工社会での集団の意思決定を調べています。

2 つの LLM ファミリーで規模を変えて比べると、集団の適応はモデルが大きいほど良くなるわけではありませんでした。ルールの採用が続き、多様な修正案が出て、合意の釣り合いがとれるのは、中くらいの規模の狭い範囲だけでした。小さなモデルはルールを変えず、大きなモデルは制限的な投票に収束し、大きさの混ざった集団は拒否権による膠着に陥りました。モデルの内部状態を調べると、投票を予測できる信号が読み取れることは、適応的なふるまいの必要条件ではあっても十分条件ではありませんでした。

### 関連する業績

- [Horibe, K., "Evolvability in Rule-Making: A Self-Amendment Game Among LLM Agents", GECCO '25 Companion, pp. 2127-2137 (2025)](https://doi.org/10.1145/3712255.3734367)
- [Horibe, K., Hatakeyama, M., Masumoto, G., Hashimoto, T., & Romero, P., "Scale-Dependent Collective Adaptation in Self-Amending LLM Societies: A Cross-Family Study of Emergent Governance", arXiv:2605.17510 (2026)](https://arxiv.org/abs/2605.17510)
