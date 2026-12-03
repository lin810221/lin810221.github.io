# 樣本外、過度配適與公平驗證

把研究自由度寫清楚，避免把偶然優勝包裝成規律。

## 研究問題先行

先定資產集合、訊號、交易時點、成本與比較基準，再看結果。若試很多門檻只保留最佳，表現可能來自搜尋過程；報告研究嘗試與失敗，比只秀最強曲線更能判斷證據。
## 時間切分

訓練資料決定模型，驗證資料作選擇，最後保留真正未用的期間。時間序列不可隨意隨機打散，重疊持有與標籤可能洩漏未來資訊。滾動或擴張窗口也須依當時資料生成交易，不用後來修訂值回填。
## 成本與可執行性

交易單位、成交延遲、借券、流動性與容量都可能改結果。先作基礎資金守恆，再加入合理不利成本，觀察優勢是否消失。避免某方法可使用未來價格、另一方法只用歷史，卻稱公平對照。
## 合成測試的能力與限制

設計路徑可精準查錯，例如同資產報酬不同順序、股債同跌、零波動與資產耗盡。它能驗證模型在指定條件下的行為，不能估真實市場未來勝率。本課沒有市場樣本外策略證據，獨立量化回測工程仍為未完成規劃。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/56.svg" target="_blank" rel="noopener" aria-label="放大PortfolioBench的實際範圍"><img src="assets/figures/56.svg" alt="表格：PortfolioBench的實際範圍。規則、hold／calendar／threshold、3種；合成路徑、baseline／early／late／joint、4條；虛構月份、每組24期、288列帳簿" loading="lazy"></a><figcaption>52項測試與18入口；所有路徑非真實行情，交易零列保留。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「PortfolioBench的實際範圍」：逐列辨識假設、定義與限制，說明哪些數字不能直接互換。再回答本單元問題：用同一資料試很多門檻，挑最好一個，再稱樣本外證據合理嗎？</p></div>

**練習：**用同一資料試很多門檻，挑最好一個，再稱樣本外證據合理嗎？

<details><summary>展開解析</summary>

不合理；選擇已使用該資料，需要保留未使用期間並揭露搜尋與成本。

</details>

## 來源與使用邊界

[CFA Institute：Diligence and Reasonable Basis](https://www.cfainstitute.org/standards/professionals/code-ethics-standards/standards-of-practice-v-a)。研究程序、情境及模型限制；成功回測不等於未來證據。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
