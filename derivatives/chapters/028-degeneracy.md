# 到期、零波動與數值邊界

價格有極限，不代表所有敏感度也有普通值。

## 先理解這個問題

BSM常用公式含剩餘時間與波動的平方根分母，不能在到期或零波動時硬代。正確做法先處理確定性極限，再決定導數是否存在。尤其在履約價折點，價格仍可定義，Delta或Gamma可能不連續或呈集中極限，不能以零填補未知。

## 定義、單位與條件

$$
V(T=0)=g(S),\quad C(\sigma=0)=\max(Se^{-qT}-Ke^{-rT},0),\quad P(\sigma=0)=\max(Ke^{-rT}-Se^{-qT},0)
$$

$g$ 是到期付款函數；$S,K>0$，$T\ge0$。零波動式沿用固定確定性利率與收益。這是價格極限，不是宣布退化點的所有Greeks均為零。

## 手算與情境判讀

現價110、履約100、恰好到期，買權價10。若現價100、一年3%、無收益且波動為零，買權仍約2.9554，因風險中性確定成長和履約價折現不相同。

## 使用邊界與檢查

本課在到期或零波動時提供有效價格，但將普通解析Greeks標為未定義，IV在到期無唯一解。輸入負波動、零現價或非有限數字則拒絕；顯示「不適用」比輸出假的零更有意義。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener"><img src="assets/figures/21.svg" alt="輸入年化與退化邊界；不以假的零填補未定義項；時間、利率與波動均需相容年化。" loading="lazy"></a><figcaption>不以假的零填補未定義項；時間、利率與波動均需相容年化。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「輸入年化與退化邊界」：找出可用價格但普通Greeks不提供的情況。 再回答本單元問題：零波動買權一定沒價值嗎？</p></div>

**練習：**零波動買權一定沒價值嗎？

<details><summary>展開解析</summary>

不一定。確定性的收益調整現價若高於折現履約價，仍有正價；要用確定性極限而非直接判零。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py bsm`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
