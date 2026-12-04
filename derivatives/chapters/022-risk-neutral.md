# 風險中性機率與無套利條件

定價權重不是股價上漲的預測機率。

## 先理解這個問題

把複製成本重新整理，可得到一組使標的按資金與收益條件成長的定價權重。稱它風險中性機率，不表示市場參與者真的不怕風險。真實的風險偏好已反映在可交易價格中；定價時則用能維持無套利的權重重新表達。

## 定義、單位與條件

$$
p^*=\frac{e^{(r-q)\Delta t}-d}{u-d},\quad V=e^{-r\Delta t}[p^*V_u+(1-p^*)V_d],\quad d\le e^{(r-q)\Delta t}\le u
$$

$u>d>0$ 為股價倍率，$r,q$ 為固定連續資金與收益率，$\Delta t>0$。中間成長因子必須落在兩倍率之間，才能有 $0\le p^*\le1$；嚴格內部對應非退化兩狀態。

## 手算與情境判讀

零利率、無收益、上倍率1.2、下倍率0.8，定價上權重是0.5。上一單元買權的20與0付款，以0.5平均得到10。即使研究者認為實體上漲機率0.7，這個複製價格也不因此改成14。

## 使用邊界與檢查

若算出負機率，應檢查模型時間步與參數，或細化網格，不可把它硬截到零再宣稱無套利。本課CRR實作明確拒絕不合條件的格點。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/17.svg" target="_blank" rel="noopener"><img src="assets/figures/17.svg" alt="定價權重與實體預測分開；付款20或0；風險中性不是實際上漲機率。" loading="lazy"></a><figcaption>付款20或0；風險中性不是實際上漲機率。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「定價權重與實體預測分開」：說明為何不以實體0.7改寫複製價。 再回答本單元問題：算出風險中性上機率1.2應怎麼辦？</p></div>

**練習：**算出風險中性上機率1.2應怎麼辦？

<details><summary>展開解析</summary>

這組格點不符合無套利條件；檢查輸入與步長。不可直接截成1後當成同一模型的正確價格。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py binomial`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
