# 買賣權平價與合成部位

同終點付款的組合應有一致今日成本。

## 先理解這個問題

同履約價與到期的買權減賣權，在每個終點都等於標的減履約價。把這個付款用收益調整後標的與零息資產複製，就得到買賣權平價。它同時是報價檢查、合成遠期與測試程式正確性的工具；不需要先假設波動率是多少。

## 定義、單位與條件

$$
C-P=Se^{-qT}-Ke^{-rT}
$$

$C,P$ 為相同標的、到期、履約價的歐式價，$r,q$ 為固定連續率。所有金額屬今日，每單位標的；已含收益調整的標的成本，不是未折現的未來價差。

## 手算與情境判讀

現價與履約價均100、一年3%、無收益，買權若約9.4134，賣權應約6.4580，兩者差約2.9554。這個差來自持有與折現，不是買權一定比賣權更值得買的投資訊號。

## 使用邊界與檢查

美式可提前履約，不能不加條件直接套同一等式。檢查實際套利要分買賣價、數量與結算日期；程式則用多組價格、收益率及期限測平價殘差，不只檢查一個漂亮例子。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener"><img src="assets/figures/12.svg" alt="歐式價格界限與平價差額；履約100、一年3%、波動20%、無收益；同條款才可比較。" loading="lazy"></a><figcaption>履約100、一年3%、波動20%、無收益；同條款才可比較。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「歐式價格界限與平價差額」：確認BSM曲線位於界限內。 再回答本單元問題：買權減賣權是否等於今日現價減未折現履約價？</p></div>

**練習：**買權減賣權是否等於今日現價減未折現履約價？

<details><summary>展開解析</summary>

一般不是；須使用收益調整後的現價及折現履約價，並符合歐式與相同條款的前提。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py parity`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
