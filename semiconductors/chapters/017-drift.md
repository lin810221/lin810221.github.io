# 電場、漂移速度與電流密度

電子速度反電場；電子傳統電流卻沿電場。

## 負電荷的兩次負號

$$
v_{n,d}=-\mu_nE,\qquad v_{p,d}=\mu_pE,
\qquad J_{n,d}=qn\mu_nE,\quad J_{p,d}=qp\mu_pE.
$$

$E$是帶符號的一維電場，$v_d$是平均漂移速度。電子電流為電子電荷乘粒子通量，因此負電荷與反向速度相乘後得到沿電場的正電流。熱運動不等於漂移，平衡熱運動平均不產生定向電流。

## 先換單位再算

取$n=10^{22}\,\mathrm{m^{-3}}$、$\mu_n=0.135\,\mathrm{m^2/(V\,s)}$、$E=100\,\mathrm{V/m}$，電子平均速度$-13.5\,\mathrm{m/s}$，傳統電流密度約$2.16\times10^4\,\mathrm{A/m^2}$。若方向改為負，兩者符號也一起改變。

低場固定遷移率代表平均動量在散射中建立穩態；不是電子沒有加速，也不是散射永遠固定。溫度、摻雜、介面與應變都可能改變遷移率。若提高電場直到載子分布顯著偏離平衡，單一線性式會失效。

從元件圖判定電流時，先選座標，再畫電場，接著分電子速度與傳統電流。直接靠箭頭記憶最容易在PN與MOS通道中出錯。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/13.svg" target="_blank" rel="noopener" aria-label="放大漂移：電子速度與傳統電流反向"><img src="assets/figures/13.svg" alt="電場向右，電子平均速度向左但電子傳統電流向右；電洞速度與電流同向。" loading="lazy"></a><figcaption>低場平均漂移；單顆載子的熱運動仍遠比平均漂移複雜。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「電場、漂移速度與電流密度」：用電荷符號解釋兩種載子電流為何可同向相加。接著回答：電場向左時，電子平均漂移與電子傳統電流各向哪邊？</p></div>

**練習：**電場向左時，電子平均漂移與電子傳統電流各向哪邊？

<details><summary>展開解析</summary>

電子平均漂移向右，電子傳統電流向左；兩者相反，電子電流仍沿電場。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py transport`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
