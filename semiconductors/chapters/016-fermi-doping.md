# 從濃度算費米位置與電阻率

把統計與輸運接起來，並保留材料參數的不確定性。

## 費米移動是對數關係

$$
E_F-E_i=k_BT\ln(n/n_i),\qquad
\varrho=\frac1{q(n\mu_n+p\mu_p)}.
$$

$\varrho$是電阻率，避免與電荷密度$\rho$混淆。先由平衡方程求載子，再由相應的遷移率模型求導電率。兩個模型不能只更新其中之一後就宣稱是真實高摻雜預測。

## 完整算例

300K、n型、完全游離，取$n=10^{16}\,\mathrm{cm^{-3}}$、$n_i=10^{10}\,\mathrm{cm^{-3}}$、$\mu_n=1350\,\mathrm{cm^2/(V\,s)}$。得到費米能階高於本質能階約$0.357\,\mathrm{eV}$；導電率約$216\,\mathrm{S/m}$，電阻率約$0.00462\,\mathrm{\Omega m}$，即$0.462\,\mathrm{\Omega cm}$。

若均勻棒長$1\,\mathrm{mm}$、截面$10^{-8}\,\mathrm{m^2}$，體電阻約$462\,\Omega$。量到的兩端電阻還可能包括接觸與引線；四點量測可降低部分接觸影響，但仍需處理幾何、電流擁擠與溫度。

一組電阻率不能唯一決定摻雜：未知遷移率、多載子、活化率與接觸可能造成不同解。實務通常需要Hall、溫度或其他獨立資訊交叉辨識。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener" aria-label="放大由凍結區到本質區"><img src="assets/figures/12.svg" alt="三區依序是未完全游離、外質主導與本質載子主導，並標示簡單近似的失效位置。" loading="lazy"></a><figcaption>此圖為區域判斷，沒有宣稱固定的溫度分界。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「從濃度算費米位置與電阻率」：對每個溫區說明哪個假設先失效；高摻雜還要另查簡併。接著回答：電阻率減半是否一定表示電子濃度加倍？</p></div>

**練習：**電阻率減半是否一定表示電子濃度加倍？

<details><summary>展開解析</summary>

只有電子主導、遷移率與溫度及其他條件不變時才可如此推論；散射、活化、多載子或接觸變化都可能改變電阻。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
