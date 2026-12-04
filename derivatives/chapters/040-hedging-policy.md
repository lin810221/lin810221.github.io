# 事前固定避險政策與公平比較

把目標、資訊與調整時點先寫好。

## 先理解這個問題

比較沒有避險、固定初始Delta與定期Delta時，應使用同一張初始合約與權利金、同一價格路徑與成本口徑。政策必須在看到未來前固定；不能在上漲路徑選某策略、下跌路徑換另一策略，再把事後最佳組合說成可交易方法。

## 定義、單位與條件

$$
\Delta_i^{\mathrm{static}}=\Delta_0,\qquad \Delta_i^{\mathrm{scheduled}}=\Delta_{\mathrm{BSM}}(S_i,K,T-t_i,r,\sigma)
$$

以上適用到期前節點，最後都清股；未避險策略持股為零。定期策略只讀當時 $S_i,t_i$ 與事先固定模型參數，不使用未來路徑或事後實現波動。

## 手算與情境判讀

HedgeBench用四條合成路徑、三策略、兩種費率形成24案。定期策略可能在某些路徑較好、在另一些路徑較差，特別是反覆調倉與跳躍；24案不是統計樣本，也不產生勝率推論。

## 使用邊界與檢查

風險政策另列最高可借金額、可用現金、追繳時點和停止規則。本課整合帳簿明示無限融資假設，保證金不足示範則另外立即平倉，兩者不能混成已驗證的實際交易系統。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/30.svg" target="_blank" rel="noopener"><img src="assets/figures/30.svg" alt="同路徑下的調倉與成本；原創震盪路徑；12月觀察，非每日；成本含初始與最終清股。" loading="lazy"></a><figcaption>原創震盪路徑；12月觀察，非每日；成本含初始與最終清股。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「同路徑下的調倉與成本」：比較定期避險有費與零費淨值。 再回答本單元問題：如何用測試抓出偷看未來？</p></div>

**練習：**如何用測試抓出偷看未來？

<details><summary>展開解析</summary>

固定前面路徑、只改最後一個價格，所有較早交易與帳目都應相同；本課包含這項因果時序檢查。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py hedge`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
