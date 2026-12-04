# 從問題選方法：固定收益決策檢查

工具的選擇應由權利、責任和風險決定。

## 先回答用途

是估價、收息、現金責任、融資還是避險？先列幣別、日期、金額及可承受缺口，再選工具。收益率最高不一定符合短期責任，低duration也不等於信用和流動性風險低。
## 再確認現金

固定、浮動、通膨、贖回、提前還款和違約現金需要不同模型。條款不全時不要直接套規則固定息票；來源及日數、交割和價格邊也要先確認。資料缺失不應用零值假裝已知。
## 選風險方向

YTM期間、連續曲線DV01、節點、利差和波動敏感度各回答不同問題。總DV01抵銷後仍查曲線、信用、基差和資金；壓力情境以精確重估及現金表互相核對，不只看標準化比率。
## 交付條件式結論

寫出何種假設下得到什麼結果、哪些證據可能推翻、哪些功能未完成。課程讓你能辨識模型適用性，不要求每個問題都輸出一個價格。若缺契約、工具、現金或校準資料，就保留待辦與停止條件，這比用精確小數掩飾不確定更可靠。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/58.svg" target="_blank" rel="noopener" aria-label="放大先由問題選模型"><img src="assets/figures/58.svg" alt="先由問題選模型。不要求每個問題都輸出單一價格，結論強度需配證據。" loading="lazy"></a><figcaption>不要求每個問題都輸出單一價格，結論強度需配證據。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「先由問題選模型」：選一個缺資料的情境，說明應停在哪一步。再回答本單元問題：同一個duration可以直接替代信用、曲線和資金檢查嗎？</p></div>

**練習：**同一個duration可以直接替代信用、曲線和資金檢查嗎？

<details><summary>展開解析</summary>

不可以。它只摘要所定利率方向，其他權利和風險需另外驗證。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
