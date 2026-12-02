# 狀態空間：觀測方程與轉移方程

把看不見的狀態、量測雜訊與動態更新分開，能統一許多預測模型。

## 線性Gaussian的基本定義
以狀態$a_t$、結果$Y_t$表示
$$
a_t=F a_{t-1}+u_t,\quad u_t\sim N(0,Q),\qquad
Y_t=H a_t+v_t,\quad v_t\sim N(0,R).
$$
還需初始狀態分布、相互與跨時獨立等條件；$F,H$是合適維度矩陣，$Q,R$是對應共變異。狀態不必是可直接量測的物理真量，可能只是方便表示趨勢、季節或ARMA動態。
## 表示能力不等於自動識別
狀態模型可處理隨時間變的矩陣、缺觀測和多變量，但狀態尺度或旋轉可能有多種等價表示；參數也可能弱識別。要從背景和模型限制解讀，不能只因圖上有latent state就宣稱找到真正機制。
本課核心以單變量局部水準教Kalman運算，正式SARIMAX和VECM等入口另以套件實測。一般高維、非線性或非Gaussian模型需要其他推論方法，不能把這個基本濾波器當成通用精確解。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大Kalman增益平衡狀態不確定與量測雜訊"><img src="assets/figures/40.svg" alt="先驗變異1時，量測變異增加，對新觀測的權重下降。" loading="lazy"></a><figcaption>增益的大小不是對資料品質的通用評分，取決於指定狀態模型。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「狀態空間：觀測方程與轉移方程」：區分量測變異R、狀態創新Q與估計不確定性P。再回答：狀態空間模型中的狀態，是否一定等於某個已被識別的真實物理量？</p></div>

**練習：**狀態空間模型中的狀態，是否一定等於某個已被識別的真實物理量？

<details><summary>展開解析</summary>

不一定。狀態可能是數學表示，尺度和分解需額外限制與背景，估計成功不等於唯一機制。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
