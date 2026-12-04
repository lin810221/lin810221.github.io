# Delta：局部方向風險與部位數量

導數單位是每一單位標的價格的價值變化。

## 先理解這個問題

Delta描述其他輸入固定時，標的價格微小變動對選擇權價值的影響。買權多頭通常為正，賣權多頭通常為負；空頭則反號。它是當前點的斜率，標的大幅移動或時間流逝後需要重新估計，不能拿一次Delta乘全部未來變動。

## 定義、單位與條件

$$
\Delta_C=e^{-qT}N(d_1),\qquad \Delta_P=e^{-qT}[N(d_1)-1],\qquad \delta V\approx\Delta\,\delta S
$$

$T>0,\sigma>0$，$d_1$ 依BSM定義；$\Delta$ 為每單位合約價對每單位現價的原始導數。組合風險要乘方向、口數與乘數，負號不可在過程中丟失。

## 手算與情境判讀

基準買權Delta約0.598706，現價微升1時一階價變約0.598706。若賣出一張乘數100的買權，方向風險約負59.8706，買入相應股數只在當前點抵銷一階。

## 使用邊界與檢查

無股利時買權Delta等於某個調整測度下權重，不能籠統說成真實上漲或到期價內機率。分數股、借券和融資都屬複製假設，正式執行還有整數取整和成本。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/22.svg" target="_blank" rel="noopener"><img src="assets/figures/22.svg" alt="Delta是當前斜率；履約100、一年3%、波動20%、無收益；空頭取反號。" loading="lazy"></a><figcaption>履約100、一年3%、波動20%、無收益；空頭取反號。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「Delta是當前斜率」：比較買權與賣權的方向。 再回答本單元問題：空頭買權Delta負0.6，用什麼方向的現貨局部避險？</p></div>

**練習：**空頭買權Delta負0.6，用什麼方向的現貨局部避險？

<details><summary>展開解析</summary>

買入約0.6單位現貨，前提是同標的、單位與乘數一致；這只抵銷當前一階風險。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py greeks`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Options Industry Council：Understanding Options Greeks](https://www.optionseducation.org/advancedconcepts/understanding-options-greeks)。Greeks是條件敏感度；本課另外明列原始導數、百分點與每日單位，避免工具口徑混用。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
