# 能帶彎曲、介面與接觸邊界

把靜電位移、材料位差與費米對準分開，能帶圖就不再靠背誦。

## 畫圖的固定順序

先標材料、位置軸與接點，再依空間電荷求電位。對同材質把導帶與價帶一起按$-q\psi$移動；熱平衡畫水平費米能階。異質介面另外加導帶差與價帶差，不能把跳階誤畫成無限電場。

$$
E_C-E_F=k_BT\ln(N_C/n),\qquad
\epsilon_2E_{2\perp}-\epsilon_1E_{1\perp}=\sigma_s.
$$

$\sigma_s$是介面自由面電荷，法向方向從材料一指向材料二。無介面面電荷時法向位移場連續，電場本身可因介電常數不同而改變。能帶的材料不連續還需由相應能帶對準資料決定。

## 用濃度回查圖形

300K同材質，導帶相對費米能階下降約$0.119\,\mathrm{eV}$，電子濃度在Boltzmann近似下增加約一百倍。若圖上導帶下降卻同時把電子濃度畫小，通常符號有錯。

接觸可以固定電化學勢並提供載子，表面可能有陷阱與固定電荷。把理想歐姆接觸邊界套到有整流障壁的接點，會得到不同物理問題。圖解必須把邊界寫在旁邊，而不是只畫漂亮曲線。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener" aria-label="放大平衡不代表漂移與擴散各自為零"><img src="assets/figures/21.svg" alt="電子濃度梯度造成擴散，其傳統電流與內建場造成的漂移電流恰好抵消。" loading="lazy"></a><figcaption>平衡時電子與電洞各自的淨電流均為零。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「能帶彎曲、介面與接觸邊界」：各畫一次電子粒子流與傳統電流，再檢查總電流為零。接著回答：兩介質沒有介面自由電荷時，電場必然相同嗎？</p></div>

**練習：**兩介質沒有介面自由電荷時，電場必然相同嗎？

<details><summary>展開解析</summary>

不必。法向位移場$\epsilon E$連續，介電常數不同時電場可不同；方向和介面電荷約定必須一致。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
