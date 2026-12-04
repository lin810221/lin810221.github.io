# 歐式價格的上下界

先檢查是否可能，再討論哪個模型合適。

## 先理解這個問題

價格界限來自可比較付款和無套利，不需要先假設常態報酬。買權不能比取得相同收益調整後標的更貴，價差複製也給出下界。這些界限必須搭配同履約價、到期、收益及折現口徑；拿不同時點的買賣報價拼在一起可能製造假的套利。

## 定義、單位與條件

$$
\max(Se^{-qT}-Ke^{-rT},0)\le C\le Se^{-qT},\quad \max(Ke^{-rT}-Se^{-qT},0)\le P\le Ke^{-rT}
$$

$S,K>0$、$T\ge0$，$r,q$ 是固定連續率，$C,P$ 為歐式今日價值。這裡假設可複製、無摩擦、無交易對手差異；美式與有離散股利的情況需另外分析。

## 手算與情境判讀

現價100、履約價100、無收益、一年3%，買權下界約2.9554、上界100。報價1超出這組理想條件下的界限，先查輸入、時間與條款，而不是強迫模型找一個負波動率。

## 使用邊界與檢查

實際可套利還需使用可成交買賣價、借券與資金能力，不能只看中間價。價格靠近界限時，隱含波動率解可能退化或超出數值工具的搜尋範圍。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener"><img src="assets/figures/12.svg" alt="歐式價格界限與平價差額；履約100、一年3%、波動20%、無收益；同條款才可比較。" loading="lazy"></a><figcaption>履約100、一年3%、波動20%、無收益；同條款才可比較。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「歐式價格界限與平價差額」：確認BSM曲線位於界限內。 再回答本單元問題：上述條件下買權報1，應先做什麼？</p></div>

**練習：**上述條件下買權報1，應先做什麼？

<details><summary>展開解析</summary>

先查報價單位、時間、契約、收益與可成交條件；它低於該理想模型下界，不能以任意波動率修補不一致輸入。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
