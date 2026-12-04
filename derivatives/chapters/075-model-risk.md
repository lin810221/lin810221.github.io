# 模型風險與不可辨識的差異

同樣匹配今天價格，未來風險仍可能不同。

## 先理解這個問題

多個模型可能都匹配有限報價，但對未報價區域、跳躍、相關與極端情境給出不同答案。校準誤差很小並不代表模型風險消失。應比較替代假設、資料不確定性及用途限制，並明確指出哪些差異目前沒有足夠資訊判定。

## 定義、單位與條件

$$
\mathrm{Model\ spread}=\max_{m\in\mathcal M}V^{(m)}-\min_{m\in\mathcal M}V^{(m)}
$$

$\mathcal M$ 是事先列明且各自有合理用途的候選模型集合；差距只是敏感度摘要，不是統計信賴區間，也不保證包含真實可成交價格。

## 手算與情境判讀

三種合理假設估值9、10、12，差距3提示需要解釋分布、收益或波動結構差異；不能直接宣布真價一定在9至12，也不能選最高價作績效、最低價作風險。

## 使用邊界與檢查

本課BSM、CRR與Monte Carlo主要是在相近理論下交叉數值驗證，並非三個充分不同的市場風險模型。要研究厚尾或隨機波動，需另定模型、資料和校準，不能只換算法名稱。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/57.svg" target="_blank" rel="noopener"><img src="assets/figures/57.svg" alt="模型差距與事故流程；差額不是自動等於損失；模型價格區間也不是統計保證。" loading="lazy"></a><figcaption>差額不是自動等於損失；模型價格區間也不是統計保證。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「模型差距與事故流程」：區分數值差異、真價與對帳差額。 再回答本單元問題：BSM與CRR一致是否消除了跳躍模型風險？</p></div>

**練習：**BSM與CRR一致是否消除了跳躍模型風險？

<details><summary>展開解析</summary>

沒有。它們可能近似同一連續擴散假設；一致主要支持數值實作，不能驗證被省略的跳躍。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
