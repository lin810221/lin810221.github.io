# 持有成本與新遠期價格

比較今天買入持有，和未來才買入的全部現金。

## 先理解這個問題

在可借貸、可交易並可複製的理想市場，買入標的需要資金，持有期間可能收到收入或付出儲存成本。遠期交割價必須與這條持有路徑一致，否則存在可執行的套利機會。這是一個條件價格關係，並沒有使用投資人的實體預期報酬。

## 定義、單位與條件

$$
F_{0,T}=S_0e^{(r-q)T},\qquad F_{0,T}^{\mathrm{commodity}}=S_0e^{(r+u-y)T}
$$

$S_0>0$、$T\ge0$，$r$ 為連續資金率，$q$ 為連續收益率；商品式的 $u$ 是儲存成本率，$y$ 是便利收益率。利率與收益假設固定，收入可按模型再投資。

## 手算與情境判讀

現價100、$r=3\%$、$q=1\%$、一年期，新遠期價約102.0201。若把股票預期上漲8%直接代入，得到的是另一種預測，不能用來取代無套利交割價。

## 使用邊界與檢查

商品不一定可無限制放空或儲存，便利收益也不是持有人固定收到的現金股息；庫存約束可能只支持界限而非簡單等式。已知離散股利應逐筆處理，不能任意塞進固定收益率。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/05.svg" target="_blank" rel="noopener"><img src="assets/figures/05.svg" alt="持有成本與新遠期價；現價100、連續收益，為條件價格關係，非價格預測。" loading="lazy"></a><figcaption>現價100、連續收益，為條件價格關係，非價格預測。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「持有成本與新遠期價」：比較固定收益率下資金率如何改變遠期。 再回答本單元問題：預期股價漲8%，是否應把遠期價訂108？</p></div>

**練習：**預期股價漲8%，是否應把遠期價訂108？

<details><summary>展開解析</summary>

不必然。理想可複製條件下，新遠期價由現價、資金、收益與期間決定，和實體預測報酬分開。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py forward`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
