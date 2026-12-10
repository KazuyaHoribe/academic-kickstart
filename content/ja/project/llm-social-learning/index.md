---
title: "LLMエージェントの社会的学習と協力"
summary: "大規模言語モデル（LLM）エージェントが他者からどう学び、協力をどう保つのかを、人間の行動科学の課題で調べています。"
tags: ["LLM agents", "Social learning", "Cooperation"]
date: "2026-12-05"
weight: 1
external_link: ""
image:
  caption: ""
  focal_point: "Smart"
  preview_only: false
---

AI エージェントは、その振る舞いを理解するより速く社会の中に入りつつあります。このプロジェクトでは、LLM エージェントが他者の情報をどう使うのか、そしてどんなときに「集合知」が不適応な同調に変わるのかを調べています。

人間の社会的学習の研究で使われてきた、環境が途中で変わる多腕バンディット課題（Toyokawa, Whalen & Laland, 2019）に LLM エージェントを置き、選択に強化学習モデルを当てはめます。社会的学習の戦略は、エージェントの記憶の仕組み、集団の大きさ、相手によって変わります。

もう一つの柱は協力です。戦略を自然言語のプロンプトとして表し、世代を超えた文化的伝達で進化させる間接互恵の寄付ゲームでは、フリーライダーの侵入への強さが LLM ごとに 10 倍以上違いました。その強さを予測するのは、裏切り者をどれだけ厳しく排除するか（Image Scoring に近い仕組み）で、Leading-Eight の L1 規範への従い方ではありませんでした。

### 関連する業績

- [Horibe, K., Abe, M., Ezaki, T., Romero, P., & Toyokawa, W., "Memory System, Group Size and Opponents Modulate Social Learning Strategies in Large Language Models", HBES 2026 (talk)](https://airess.fgses-um6p.ma/hbes2026)
- [Horibe, K., Itao, K., & Toyokawa, W., "Emergence of Reputation-Based Cooperation in LLM Agents", arXiv:2608.04507 (2026)](https://arxiv.org/abs/2608.04507)
- [堀部和也, 阿部真人, 江崎貴裕, ピーター・ロメロ, 豊川航, JSAI 2026, 2I1-OS-49-04](https://doi.org/10.11517/pjsai.JSAI2026.0_2I1OS4904)
- [堀部和也, 豊川航, JSAI 2025, 1L3-OS-34-02](https://doi.org/10.11517/pjsai.JSAI2025.0_1L3OS3402)
