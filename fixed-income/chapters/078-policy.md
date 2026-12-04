# 寫出一份固定收益風險政策

用事前規則管理責任與資料，保留可檢查紀錄。

## 範圍與責任

寫用途、幣別、責任日期、最低現金、決策與執行權限。定義可投工具、禁止條款和需額外核准事項，不讓模型輸出自動成為交易指令。若只是學習，可全用虛構金額，不必提供真實帳戶或個資。
## 風險和資金

列部位總額、淨與總DV01、節點、信用、幣別及流動性限額，另列融資到期、haircut、保證金及可動用現金。限額應和可承受責任相容，不從任意歷史好結果倒推一個剛好通過的門檻。
## 情境與行動

明示平移、扭轉、信用、資金及退出情境，設定資料失效、額度不足或超限時如何處理。事前寫複查、再平衡和停止規則，避免事後換策略。沒有校準的情境不標機率或信心水準。
## 使用模板

離線 `study/risk-policy.md`和三份CSV整理債券條款、曲線輸入及避險紀錄。把已確認事實、分析假設和未取得資料分開，保存版本與來源。本地模板沒有傳送內容或銀行連線，也不形成法定風控、稅務或正式估值認證。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/59.svg" target="_blank" rel="noopener" aria-label="放大風險政策的四張表"><img src="assets/figures/59.svg" alt="風險政策的四張表。模板只存在本地；未傳送個人或企業財務輸入。" loading="lazy"></a><figcaption>模板只存在本地；未傳送個人或企業財務輸入。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「風險政策的四張表」：寫出一個事前停止規則及需要的證據。再回答本單元問題：政策為何要在事前寫下複查與停止規則？</p></div>

**練習：**政策為何要在事前寫下複查與停止規則？

<details><summary>展開解析</summary>

避免用事後資訊修改規則，並讓超限或資料失效時有可追溯行動。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
