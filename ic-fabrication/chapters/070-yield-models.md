# 良率分母、Poisson與群聚模型

先定義什麼通過、以什麼為分母，再選合適缺陷分布。

## 不同良率不能混算

晶圓出片、可測晶粒、電性通過、封裝通過與最終出貨的分母不同。缺測、重測、重工和報廢如何處理，會改變數字；只有百分比沒有資料契約，很難比較。

## 兩個隨機缺陷模型

$$
Y_P=e^{-D_0A},\qquad
Y_{NB}=\left(1+\frac{D_0A}{\alpha}\right)^{-\alpha}.
$$

第一個假設均勻獨立Poisson致命缺陷；第二個以參數$\alpha$描述相應混合／群聚變化，$\alpha$很大趨近Poisson。相同平均缺陷下，群聚模型可留下更多零缺陷區，不是缺陷變有益。

$D_0=1\,\mathrm{cm^{-2}}$、面積$1\,\mathrm{cm^2}$，Poisson約36.8%；$\alpha=2$時負二項約44.4%。這只算指定缺陷模型，不含全部系統性、參數或可靠度失效。

量測資料需辨認缺陷是否致命及敏感面積；不能直接把空氣微粒或任意檢測總數塞進$D_0$。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/53.svg" target="_blank" rel="noopener" aria-label="放大面積與缺陷良率模型"><img src="assets/figures/53.svg" alt="在固定缺陷密度下，晶粒面積增加使無致命缺陷機率下降；群聚模型和Poisson假設不同。" loading="lazy"></a><figcaption>每平方厘米密度一個的教學假設；只算指定隨機缺陷，未含系統性與參數失效。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「良率分母、Poisson與群聚模型」：檢查面積與缺陷密度單位，再說明群聚模型較高並非缺陷變有益。再檢查：負二項模型比Poisson給高良率，是否表示應該增加缺陷群聚？</p></div>

**練習：**負二項模型比Poisson給高良率，是否表示應該增加缺陷群聚？

<details><summary>展開解析</summary>

不是。那是在不同分布假設下的描述，不能當成改善建議；目標仍是控制缺陷與失效。

</details>

## 選讀：可重算的模型

完整解壓程式包，在 `examples` 執行 `python run_models.py yield`。這是明列條件的解析估計或合成資料；不是設備recipe、實際晶圓量測或製程TCAD。核心讀圖與練習不需程式。

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
