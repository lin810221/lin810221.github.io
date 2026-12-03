# PortfolioBench：三規則、四路徑與時點

用完整投資帳簿練習可重算的研究。

## 固定起點與流量

起始一百萬元，目標股票60%、債券30%、現金10%；24個虛構月份。前12期月初各投入10000，後12期月初各要求提款15000。每側交易費0.1%、年資產費0.4%都是教學假設，沒有引用實際商品或法定稅率。
## 每期事件順序

先按目前部位比例處理外部流量並扣流量費；再只用此時持有判斷日曆或門檻，費用自籌回目標；之後承受本月資產總報酬，最後扣依年費乘法換算的月費。時間加權報酬以月初外部流量後、尚未扣成本的本金作分母，因此反映所有模型成本。
## 三種維護規則

hold不作額外再平衡，calendar在第6、12、18、24期月初回目標，threshold在最大絕對偏離嚴格超過5點時回目標。全部使用相同流量與成本，沒有預測訊號，也沒有對每個情境另挑最佳參數。
## 四條合成路徑

baseline為固定公式生成，early_crash含早期股票衝擊，late_crash將同組月報酬反序，joint_shock讓股債同跌。每條均非歷史觀測。輸出保存明細、來源雜湊與結果，不以單條合成勝出推論市場最優策略。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/57.svg" target="_blank" rel="noopener" aria-label="放大同一baseline，不同規則的封存終值"><img src="assets/figures/57.svg" alt="長條圖：同一baseline，不同規則的封存終值。hold為1153374.8283863782；calendar為1146625.2411510167；threshold為1151532.1654569064" loading="lazy"></a><figcaption>初始百萬、前12期初投入1萬、後12期初取1.5萬；含假設交易及資產費，非勝率。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「同一baseline，不同規則的封存終值」：讀出金額與方向，對照本節公式，指出結果依賴哪些條件。再回答本單元問題：PortfolioBench的月初決策能使用當月報酬嗎？</p></div>

**練習：**PortfolioBench的月初決策能使用當月報酬嗎？

<details><summary>展開解析</summary>

不能。流量與再平衡先處理，之後才施加本月報酬，規則沒有看未來。

</details>

## 來源與使用邊界

[CFA Institute：Diligence and Reasonable Basis](https://www.cfainstitute.org/standards/professionals/code-ethics-standards/standards-of-practice-v-a)。研究程序、情境及模型限制；成功回測不等於未來證據。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
