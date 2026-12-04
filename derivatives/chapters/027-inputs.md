# 估值輸入、年化與可用資訊

漂亮公式不能修補錯誤的資料時點。

## 先理解這個問題

每一張估值表都應保存估值時刻、到期、標的、履約價、收益假設、利率口徑與波動來源。年化不能只寫「20」而沒有百分比，剩餘日數也不能任意把交易日與曆日混合。若使用歷史波動，樣本只能來自估值時已可取得的資訊。

## 定義、單位與條件

$$
\widehat\sigma_{\mathrm{ann}}=s_{\mathrm{log\ return}}\sqrt A,\quad T=\frac{D}{365}
$$

$s$ 為指定頻率對數報酬樣本標準差，$A>0$ 為每年同頻率期數；平方根年化需近似獨立、同分布與穩定變異。教材到期採剩餘曆日 $D\ge0$ 除365，是明示簡化日數而非市場通則。

## 手算與情境判讀

若每日對數報酬標準差1%、假設一年252個獨立交易日，年化約15.8745%。但30曆日剩餘期限仍約0.08219年，不應同時把它當30個交易日而未說明。

## 使用邊界與檢查

現金股利、特殊交割與利率曲線需用相應模型。不要用到期後才知道的實現波動去填當時的估值，再把結果說成事前可預測；資料版本和取得時間都要記錄。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener"><img src="assets/figures/21.svg" alt="輸入年化與退化邊界；不以假的零填補未定義項；時間、利率與波動均需相容年化。" loading="lazy"></a><figcaption>不以假的零填補未定義項；時間、利率與波動均需相容年化。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「輸入年化與退化邊界」：找出可用價格但普通Greeks不提供的情況。 再回答本單元問題：為何歷史波動不能直接等於隱含波動？</p></div>

**練習：**為何歷史波動不能直接等於隱含波動？

<details><summary>展開解析</summary>

前者是指定歷史樣本的估計，後者是特定模型由市場價格反解的參數，包含不同資訊與定價權重。

</details>

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
