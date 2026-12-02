# 間歇需求：Croston、SBA與TSB

大量零值可能代表等待機制，需分開處理需求大小與發生間隔。

## 以非零事件更新Croston
第$i$個非零需求大小$q_i$、間隔$\tau_i$，用相同平滑係數$0<\alpha\le1$更新
$$
z_i=\alpha q_i+(1-\alpha)z_{i-1},\quad
p_i=\alpha\tau_i+(1-\alpha)p_{i-1},\quad\hat y=z_i/p_i.
$$
零需求期間不更新這兩個狀態；初始化與間隔起點需明列。SBA常用近似修正$(1-\alpha/2)z_i/p_i$，不是對任意需求機制都精確無偏的定理。
## 需求消失需要不同處理
TSB改為每期更新發生機率，非零時再更新大小：
$$
\pi_t=\alpha\mathbf1\{y_t>0\}+(1-\alpha)\pi_{t-1},\quad
z_t=\begin{cases}\beta y_t+(1-\beta)z_{t-1},&y_t>0,\\z_{t-1},&y_t=0,\end{cases}
$$
其中$0<\alpha,\beta\le1$，此處alpha是發生率、beta是大小平滑，不強制等於Croston的同一係數。預測為$\pi_tz_t$。因此連續零可讓預測下降，而Croston通常保持不變。
例子若大小估4、機率0.25，alpha0.2且連續三個零，機率變0.128，預測0.512。這是指定更新模型，不是已知真實需求消失機率。核心實算Croston與SBA，TSB在此完整教定義與算例；兩者都不自動提供完整概率分布或庫存最佳決策。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/62.svg" target="_blank" rel="noopener" aria-label="放大間歇需求要分開非零大小與等待間隔"><img src="assets/figures/62.svg" alt="零、零、4、零、零、零、6、零、3，Croston分別更新大小和間隔。" loading="lazy"></a><figcaption>Croston不是完整概率模型；需求消失時TSB另更新每期發生率，需不同定義。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「間歇需求：Croston、SBA與TSB」：指出零值期間哪些狀態更新，並比較SBA修正。再回答：Croston在長段零值時為何可能不下降？TSB如何不同？</p></div>

**練習：**Croston在長段零值時為何可能不下降？TSB如何不同？

<details><summary>展開解析</summary>

Croston只在非零事件更新大小與間隔；TSB每期更新發生率，連續零可逐步降低預測，但仍需驗證需求機制。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py intermittent`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://doi.org/10.1016/j.ejor.2011.05.018)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
