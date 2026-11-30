# 施體、受體與多數少數載子

摻雜控制載子數；離子電荷與可動載子必須分開。

## 游離後誰在移動

施體提供電子後留下固定正離子；受體接受電子後留下固定負離子，價帶出現可移動電洞。n型多數是電子，p型多數是電洞，但均勻中性材料整體並不因名稱而帶淨電。

$$
\rho=q(p-n+N_D^+-N_A^-).
$$

$N_D^+,N_A^-$是已游離的雜質濃度，並非任何溫度下都等於總化學摻雜。均勻體區近似電中性時$\rho\approx0$；PN空乏區與MOS表面則可能有顯著空間電荷。

## 多數近似與少數補算

$$
n\approx N_D-N_A,\qquad p\approx\frac{n_i^2}{n}
\quad(N_D-N_A\gg n_i).
$$

此處需要n型、完全游離、非簡併與平衡。若$N_D=10^{16}$、$N_A=0$、$n_i=10^{10}\,\mathrm{cm^{-3}}$，得到電子約$10^{16}$、電洞約$10^4\,\mathrm{cm^{-3}}$。少數並非不存在；二極體與BJT的重要電流正依靠它們。

高摻雜可能同時改變游離、散射、能隙與簡併；不要把提高施體視為只改一個載子數字。若局部有電場彎曲或非平衡注入，也不能把體區的多數近似當作所有位置的精確濃度。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/10.svg" target="_blank" rel="noopener" aria-label="放大施體與受體：固定離子與可動載子"><img src="assets/figures/10.svg" alt="施體游離留下正離子並提供電子，受體捕獲電子留下負離子並產生電洞。" loading="lazy"></a><figcaption>完全游離是模型條件，低溫與深能階必須重新檢查。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「施體、受體與多數少數載子」：把固定電荷圈出來，再分辨多數載子與總體電中性。接著回答：n型材料內有許多電子，為何還可電中性？</p></div>

**練習：**n型材料內有許多電子，為何還可電中性？

<details><summary>展開解析</summary>

電子的負電荷由固定游離施體的正電荷等平衡；n型代表載子種類比例，並非整塊材料的淨電荷符號。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
