# 濃度梯度、擴散與符號

粒子向低濃度擴散；電流方向還要乘載子的電荷。

## 從粒子通量推電流

$$
\Gamma_n=-D_n\frac{dn}{dx},\qquad
J_{n,diff}=qD_n\frac{dn}{dx},\qquad
J_{p,diff}=-qD_p\frac{dp}{dx}.
$$

$\Gamma_n$是電子粒子通量，$D_n,D_p$是擴散係數。濃度隨右方降低時，電子粒子通量向右，電子傳統電流向左。電洞帶正電，粒子與電流方向相同。

## 完整輸運方程

$$
J_n=qn\mu_nE+qD_n\frac{dn}{dx},\qquad
J_p=qp\mu_pE-qD_p\frac{dp}{dx}.
$$

這裡假設局部漂移擴散模型成立，材料與溫度條件已知。若電子濃度在$1\,\mathrm{\mu m}$內由$2\times10^{20}$降至$10^{20}\,\mathrm{m^{-3}}$，梯度約$-10^{26}\,\mathrm{m^{-4}}$；取$D_n=0.003\,\mathrm{m^2/s}$，電子擴散電流密度約$-4.81\times10^4\,\mathrm{A/m^2}$。

漂移與擴散可以同時存在，也可以恰好抵消。不能只看濃度梯度就判斷總電流，還要知道電場與邊界。若沒有建立穩態，濃度本身還會隨時間改變，必須加入連續方程。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/14.svg" target="_blank" rel="noopener" aria-label="放大擴散：粒子向低濃度，電流還要看電荷"><img src="assets/figures/14.svg" alt="電子濃度向右下降，電子粒子擴散向右而電子傳統電流向左。" loading="lazy"></a><figcaption>電洞的擴散傳統電流與粒子流同向。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「濃度梯度、擴散與符號」：在濃度曲線畫斜率，再由負電荷判定電流符號。接著回答：電子濃度向右增加，電子粒子擴散與電子電流各朝哪邊？</p></div>

**練習：**電子濃度向右增加，電子粒子擴散與電子電流各朝哪邊？

<details><summary>展開解析</summary>

電子粒子向左擴散，因電子帶負電，電子擴散傳統電流向右；符號由梯度與電荷共同決定。

</details>

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
