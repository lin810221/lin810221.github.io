# 最小變異避險比率與口數

統計比率需要轉成可交易的契約規模。

## 先理解這個問題

完全相同標的的一對一抵銷不是所有避險的通用答案。若只能用相關期貨，常以樣本共變異估計使價格變動變異最小的比率。這個目標不會自動最小化尾端損失、補款或會計波動，也不代表樣本相關在下一期保持不變。

## 定義、單位與條件

$$
h^*=\frac{\operatorname{Cov}(\Delta S,\Delta F)}{\operatorname{Var}(\Delta F)},\qquad n^*=h^*\frac{Q_S}{Q_F}
$$

$Q_S$ 是現貨數量，$Q_F$ 是每口對應數量，$h^*$ 為價格變動的空頭工具比率；價格單位及觀察期間必須相容，分母須大於零。使用報酬回歸則需改用一致的價值換算。

## 手算與情境判讀

若共變異為6、期貨變異為4，比率為1.5；現貨100單位、每口10單位，需要空15口。整數取整、估計誤差與現金限制都應寫進最後決策，不能只報1.5。

## 使用邊界與檢查

樣本要先按時間切分並避免未來資料。期貨變動全為零時，分母為零，本課回傳未定義而非零避險需求；期限、合約與樣本變更均需重新評估。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/09.svg" target="_blank" rel="noopener"><img src="assets/figures/09.svg" alt="基差殘差與交叉避險；現貨100→90、期貨102→91；基差由負2變負1。" loading="lazy"></a><figcaption>現貨100→90、期貨102→91；基差由負2變負1。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「基差殘差與交叉避險」：比較現貨、空期貨及合併變動。 再回答本單元問題：期貨樣本變異為零能得到可靠比率嗎？</p></div>

**練習：**期貨樣本變異為零能得到可靠比率嗎？

<details><summary>展開解析</summary>

不能。指定估計式無法識別；需查資料、改變合適樣本或工具，不應用零當作已完成避險。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py basis`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
