# 案例預測：稅、利息與新增借款

逐年驗證現金和資產負債，不把缺口藏起來。

## 稅務規則

案例稅率固定20%作教學，營運稅與實際稅為：

$$Tax^{op}_t=\max(EBIT_t,0)\tau,\quad Tax^{actual}_t=\max(EBIT_t-I_t,0)\tau.$$

EBIT10、利息20，兩種稅分別2與0，實際當期稅盾2，不是利息乘稅率的4。模型不處理虧損抵用、遞延稅或扣除限制。
## 現金流恆等式

令實際稅盾為上述兩種稅的差，新增淨借款為 $\Delta D_t$：

$$FCFE_t=FCFF_t-I_t+(Tax^{op}_t-Tax^{actual}_t)+\Delta D_t.$$

若FCFF為負30、利息20、實際稅盾2、借款50，FCFE為2。現金式和報表都需核對，不可固定套用完整利息稅盾。
## 融資時點

利息按期初負債，新增借款在期末補足目標現金10；沒有額度上限、還本路徑及完整契約。因而某些困難情境雖可算出平衡報表，仍依賴未驗證的假想融資，不能解讀為企業可行性已通過。
## 逐列檢查

輸出檢查資產等於負債加權益、現金滾動、FCFF對資本增加、FCFE對實際稅盾。每一項殘差均保留CSV。這是對已明示模型的驗收，不把財務風險或稅務現實藏在一個「測試成功」標籤裡。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/56.svg" target="_blank" rel="noopener" aria-label="放大五年FCFF路徑：投資與現金"><img src="assets/figures/56.svg" alt="五年FCFF路徑：投資與現金。數據直接取自已驗算同版模型；負FCFF保留，不表示融資已取得。" loading="lazy"></a><figcaption>數據直接取自已驗算同版模型；負FCFF保留，不表示融資已取得。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「五年FCFF路徑：投資與現金」：解釋擴張型負現金與新增借款的關係。再回答本單元問題：EBIT10、利息20、稅20%，案例立即可用稅盾多少？</p></div>

**練習：**EBIT10、利息20、稅20%，案例立即可用稅盾多少？

<details><summary>展開解析</summary>

2，因實際稅已為零；不是4，且未加入未來損失抵用。

</details>

## 來源與使用邊界

[IFRS：IAS 7](https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows/)。現金流分類與適用年度另核對，FCFF不是法定現金流量表科目。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
