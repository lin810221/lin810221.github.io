# 歐式買權與賣權的解析公式

定義每個符號，並把價格和機率區分。

## 先理解這個問題

BSM把歐式到期付款在風險中性分布下折現積分，得到閉式解。標準常態累積函數不是一般四則運算，但可用穩定數值方法求值。兩個標準化量看似相近，卻對應不同權重；買權Delta亦不能隨意稱為任何情況下的履約機率。

## 定義、單位與條件

$$
d_1=\frac{\ln(S/K)+(r-q+\sigma^2/2)T}{\sigma\sqrt T},\quad d_2=d_1-\sigma\sqrt T\\ C=Se^{-qT}N(d_1)-Ke^{-rT}N(d_2),\quad P=Ke^{-rT}N(-d_2)-Se^{-qT}N(-d_1)
$$

$S,K>0$，$T>0$ 為剩餘年，$\sigma>0$ 為年化波動；$r,q$ 為連續率，$N$ 為標準常態累積分布。$C,P$ 均為每單位標的的今日歐式價，並非到期付款。

## 手算與情境判讀

設現價與履約價100、一年、利率3%、收益0、波動20%，買權約9.413403，賣權約6.457957。先檢查兩值非負、符合界限，再檢查差額約2.955447符合平價。

## 使用邊界與檢查

公式不直接定價美式、障礙、亞式或有離散股利的契約。本課Python以穩定的互補誤差函數計常態累積，前端另以數值積分交叉核對，避免只測自己的同一段程式。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener"><img src="assets/figures/20.svg" alt="BSM歐式今日價格；履約100、一年3%、波動20%、收益0；到期前曲線平滑。" loading="lazy"></a><figcaption>履約100、一年3%、波動20%、收益0；到期前曲線平滑。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「BSM歐式今日價格」：比較現價變動下買權與賣權。 再回答本單元問題：20%波動在程式輸入應寫20還是0.2？</p></div>

**練習：**20%波動在程式輸入應寫20還是0.2？

<details><summary>展開解析</summary>

寫0.2，因模型採小數年化波動；把20輸入將變成2000%，本工具會拒絕超出支援範圍。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py bsm`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
