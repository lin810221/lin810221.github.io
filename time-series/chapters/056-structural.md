# 局部線性趨勢、隨機季節與結構模型

讓水準和趨勢可隨時間變動，需要明列過程雜訊與初始化。

## 水準與趨勢的動態
一種局部線性趨勢為
$$
\ell_t=\ell_{t-1}+b_{t-1}+\eta_t,\qquad
b_t=b_{t-1}+\zeta_t,\qquad Y_t=\ell_t+s_t+\varepsilon_t.
$$
各創新需指定均值、共變異與獨立結構；固定趨勢是部分過程變異為零的特殊情況。隨機季節可再用限制相位總和的狀態表示，而不是任意加入每期獨立季節數。
## 彈性與估計難度
過程變異大可讓狀態快速改變，也可能把噪音當機制漂移；變異接近零又可能落在邊界。參數弱識別、短序列和初始化會影響結果，不應只憑一條平滑趨勢判斷模型好壞。
statsmodels的`UnobservedComponents`提供正式結構模型API；本課核心實作的是局部水準濾波，主專題則以SARIMAX的狀態空間預測做完整回測。這裡完整介紹結構方程與方法範圍，但沒有冒稱已把所有結構模型和一般平滑方法逐一擬合。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大過濾與平滑使用的資訊截止不同"><img src="assets/figures/42.svg" alt="filter在t只使用至t；smoother可使用訓練區段之後資料。" loading="lazy"></a><figcaption>本課核心實作單邊過濾；一般平滑與多維模型另由正式套件處理。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「局部線性趨勢、隨機季節與結構模型」：說明平滑後狀態為何不能直接當作當時的即時特徵。再回答：把趨勢過程雜訊設得很大，是否一定更能抓到真實趨勢？</p></div>

**練習：**把趨勢過程雜訊設得很大，是否一定更能抓到真實趨勢？

<details><summary>展開解析</summary>

不一定。它更快適應，也更容易追逐量測噪音；需核對識別、初始化與保留預測。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
