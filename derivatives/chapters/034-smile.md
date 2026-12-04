# 波動微笑、偏斜與期限曲面

一個波動率不能同時描述整張市場報價。

## 先理解這個問題

若所有相同標的選擇權都完全符合固定波動BSM，反解IV應相同。市場常見不同履約價與到期的IV，稱微笑、偏斜及期限結構。這些形狀反映價格對尾端、供需與模型限制的共同訊息，不能單憑曲線斜率推斷真實崩盤機率。

## 定義、單位與條件

$$
k=\ln(K/F_{0,T}),\qquad w(k,T)=\sigma_{\mathrm{imp}}(k,T)^2T
$$

$k$ 為對數遠期價內外程度，$K,F>0$；$w\ge0$ 為總隱含變異，$T>0$。比較不同期限需先對齊遠期與收益，這是曲面座標，不是完整無套利參數模型。

## 手算與情境判讀

假設同一年期遠期100，履約80、100、120的IV分別30%、20%、22%，是原創偏斜例，不是實際市場觀測。比較期限時，一年20%的總變異0.04，兩年18%的總變異0.0648，不能只看年化波動下降。

## 使用邊界與檢查

插值IV不自動保證價格單調、凸性或跨期一致；實務需在相同標的收益及折現口徑下檢查。本課呈現與解讀形狀，未宣稱已校準完整套利自由曲面。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/26.svg" target="_blank" rel="noopener"><img src="assets/figures/26.svg" alt="原創波動偏斜與期限座標；原創三點：總隱含變異還需乘期限，插值不自動保證無套利。" loading="lazy"></a><figcaption>原創三點：總隱含變異還需乘期限，插值不自動保證無套利。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「原創波動偏斜與期限座標」：指出曲線是合成示意而非行情。 再回答本單元問題：兩年IV低於一年，總隱含變異也一定較低嗎？</p></div>

**練習：**兩年IV低於一年，總隱含變異也一定較低嗎？

<details><summary>展開解析</summary>

不一定。總變異還乘期限；本例兩年18%的0.0648高於一年20%的0.04。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
