# 交錯實施：先定義群組時間ATT

開始時點不同時，日曆期、處置群組和暴露長度都要保留。

## 群組與時間目標
令$G=g$表示首次處置期，$G=\infty$是未處置者。對$t\ge g$，定義
$$
\operatorname{ATT}(g,t)=\mathbb E[Y_t(g)-Y_t(0)\mid G=g].
$$
在無預期、適當組成和對never-treated平行趨勢等條件下，簡單無條件識別為
$$
\mathbb E[Y_t-Y_{g-1}\mid G=g]
-\mathbb E[Y_t-Y_{g-1}\mid G=\infty].
$$
這不是宣稱所有情況都需never-treated；尚未處置者也可能作比較，但需在所用時點仍未受處置或預期影響，並滿足相應假設。
## 本課的明列簡化
合成平衡面板有early在1開始、late在4開始及never三群，處置一旦開始便持續。每個群組時間效果以開始前一期作基準、never作比較，能重現已知異質效果，最大數值差約為浮點誤差。
這是清楚的小型識別算例，並非完整Callaway–Sant’Anna套件實作；沒有涵蓋所有條件平行、重複橫斷面或正式同時推論。若處置可反覆進出、暴露有劑量或預期窗口，需重新定義群組和策略，不能硬套首次處置標記。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/43.svg" target="_blank" rel="noopener" aria-label="放大交錯實施同時有日曆時間、群組與暴露長度"><img src="assets/figures/43.svg" alt="early在1起、late在4起，never未處置；同一時間各群可能處於不同狀態。" loading="lazy"></a><figcaption>原創平衡面板；處置一旦開始便持續，沒有反覆進出或預期效果。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「交錯實施：先定義群組時間ATT」：指出哪些群已被處置，不可隨意當作另一群的乾淨對照。再用本節條件回答：把已處置很久的早期組直接當晚期組的乾淨對照，可能有何問題？</p></div>

**練習：**把已處置很久的早期組直接當晚期組的乾淨對照，可能有何問題？

<details><summary>展開解析</summary>

其結果已含自己的處置效果；在效果異質或動態時，會污染想要的未處置比較。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py staggered`。核心閱讀不需程式；模型、估計式、有限樣本結果與真實因果證據各自標示。

## 方法來源與適用界線

[原作者或正式方法來源](https://arxiv.org/abs/1803.09015)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
