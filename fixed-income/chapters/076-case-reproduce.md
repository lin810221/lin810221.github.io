# 重現BondBench與完整性核對

把已執行計算和環境、版本、假設一起保存。

## 核心閱讀不需環境

80單元、60張圖及20個互動實驗在本地閱讀器可用；案例面板來自已執行CSV轉出的三十六組結果，不需要行情或API。進度筆記依課程獨立保存，實驗輸入不送出也不保存。
## 選讀命令

完整解壓程式包後，在 `examples` 執行 `python -m unittest -q`，再用 `python run_examples.py --list`選20個命令入口，最後 `python bondbench.py --output reports/replay`。輸出資料夾必須尚未存在，以保留舊證據並避免無意覆寫。
## 核對項目

66項測試、10CSV、摘要及結果manifest可逐一檢查。五份來源雜湊以文字LF正規化，結果則按原始位元組；不同環境先分清換行、環境欄及數值差異，不能只因檔名相同就說重現。
## 不作功能外推

實作包括規則債、兩種日數、曲線、風險、repo、明示隔夜複利及受限交換和信用算例；沒有真實日曆、OAS、MBS與CDS完整模型或融資保證金引擎。執行成功證明原創規則可重算，不代表市場價格、未來政策或信用已被驗證。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/57.svg" target="_blank" rel="noopener" aria-label="放大案例結果：期間配對仍有扭轉損失"><img src="assets/figures/57.svg" alt="案例結果：期間配對仍有扭轉損失。數據取自同版已驗算原創模型；不是持有期報酬或獨立市場證據。" loading="lazy"></a><figcaption>數據取自同版已驗算原創模型；不是持有期報酬或獨立市場證據。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「案例結果：期間配對仍有扭轉損失」：比較期間配對與現金配對，解釋零剩餘的條件。再回答本單元問題：為何重現時要求新的輸出資料夾？</p></div>

**練習：**為何重現時要求新的輸出資料夾？

<details><summary>展開解析</summary>

保留原始證據、參數與版本，避免覆寫後失去比較依據。

</details>

## 來源與使用邊界

[Python：Official Downloads](https://www.python.org/downloads/)。2026-12-04查核最新穩定版3.15.2，選讀程式採標準函式庫並實際執行。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
