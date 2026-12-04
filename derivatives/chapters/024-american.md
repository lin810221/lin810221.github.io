# 美式提前履約與延續價值

每一個可履約節點都要比較兩個選擇。

## 先理解這個問題

美式選擇權的持有人可在契約允許的時點行使，所以節點價值不能只取未來折現。應比較立即履約和繼續持有，取對持有人較大的值。價內不等於應該立即行使，因為履約可能放棄剩餘時間價值或改變現金取得時點。

## 定義、單位與條件

$$
V_{i,j}^{A}=\max\left(g(S_{i,j}),e^{-r\Delta t}[p^*V_{i+1,j+1}^{A}+(1-p^*)V_{i+1,j}^{A}]\right)
$$

$g$ 為立即履約付款，買權為 $(S-K)^+$，賣權為 $(K-S)^+$。其餘參數沿用合格CRR樹；節點比較是離散允許時點的近似，美式連續時點需看網格收斂。

## 手算與情境判讀

在無股利、非負利率的理想條件下，美式買權通常不應提前履約，樹價應與歐式買權一致。深價內賣權則可能因提早取得履約價現金而有行使價值，因此美式賣權至少不低於同條件歐式。

## 使用邊界與檢查

有股利、負利率、借券與費用時，不能無條件套用無股利結論。美式定價不可直接使用歐式BSM價格或將歐式買賣權平價當相等檢查。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener"><img src="assets/figures/18.svg" alt="CRR網格與解析基準；現價履約100、一年3%、波動20%；樹為近似，美式需逐節點比較。" loading="lazy"></a><figcaption>現價履約100、一年3%、波動20%；樹為近似，美式需逐節點比較。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「CRR網格與解析基準」：比較偶奇步誤差，不只看單一點。 再回答本單元問題：為何美式賣權可能比歐式貴？</p></div>

**練習：**為何美式賣權可能比歐式貴？

<details><summary>展開解析</summary>

美式多了提前行使的選擇，不能減少持有人可選集合；有些節點提前取現較有利，形成額外價值。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py binomial`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
