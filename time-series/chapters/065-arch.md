# ARCH：不相關的殘差仍可能有波動叢聚

條件變異是可隨歷史改變的狀態，與均值方程需要分開描述。

## 變異取決於過去平方誤差
令$\varepsilon_t=\sqrt{h_t}z_t$，標準化創新$z_t$與過去獨立、均值零、變異1。ARCH可寫成
$$
h_t=\omega+\sum_{j=1}^{q}\alpha_j\varepsilon_{t-j}^2,
\qquad\omega>0,\quad\alpha_j\ge0.
$$
非負條件讓變異有意義；有限無條件變異還需相應限制，例如常見條件$\sum_j\alpha_j<1$。這和所有更高階矩存在或嚴格平穩的完整條件不同。
## 先檢查均值，再檢查變異
大誤差提高後續條件變異，因此平方或絕對殘差可能成串偏大，即使原殘差ACF接近零。均值方程若仍有季節或轉折，亦可能假裝成波動叢聚，不能只看平方圖就跳到GARCH。
創新可採常態或其他分布，但分布與尺度需明列。若資料其實是計數、率或水準，不應只因看到變動就套用報酬型波動模型。這裡先建立變異遞迴和資訊索引，後續再以合成資料實際估參與預測。

## 無條件變異與存在條件
在上述標準化創新與相應平穩條件下，若$\sum_j\alpha_j<1$，
$$
\mathbb E[h_t]=\operatorname{Var}(\varepsilon_t)
=\frac{\omega}{1-\sum_j\alpha_j}.
$$
例如$\omega=0.2$、單一ARCH係數0.5，長期變異為0.4。四階矩或更厚尾的行為還有額外條件，不能因二階矩公式可算就認定全部標準誤與尾部近似都有效。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/49.svg" target="_blank" rel="noopener" aria-label="放大GARCH讓大的殘差提高後續條件變異"><img src="assets/figures/49.svg" alt="指定GARCH在一次大殘差後的變異路徑。" loading="lazy"></a><figcaption>原始殘差不相關不代表平方殘差沒有相依；這裡沒有估價或投資建議。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「ARCH：不相關的殘差仍可能有波動叢聚」：辨識輸出的h是在看到本期創新之前還是之後。再回答：原殘差幾乎不相關，平方卻成串偏大，是否和ARCH概念衝突？</p></div>

**練習：**原殘差幾乎不相關，平方卻成串偏大，是否和ARCH概念衝突？

<details><summary>展開解析</summary>

不衝突。均值的線性相依與條件變異相依不同，ARCH正是描述這類波動結構。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://bashtage.github.io/arch/univariate/forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
