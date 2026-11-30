# 表面電荷、Poisson積分與門檻

從載子統計積分出電荷，可看見空乏近似何時不夠。

## 理想平衡的電荷關係

對均勻p型半無限體、體區電場為零，令$u=\psi_s/V_T$：

$$
Q_s=-\operatorname{sgn}(\psi_s)\sqrt{2\epsilon_sk_BT\left[p_0(e^{-u}+u-1)+n_0(e^u-u-1)\right]}.
$$

這是Boltzmann、完全游離的理想平衡一維結果。$n_0p_0=n_i^2$，體區電中性；沒有量子侷限、陷阱或非平衡深空乏。零附近用級數避免數值相消，程式不是把小負數硬取絕對值來掩蓋錯誤。

## 空乏近似給入門門檻

$$
Q_{dep}\approx-\sqrt{2q\epsilon_sN_A\psi_s},\qquad
V_{T0}=V_{FB}+2\phi_F+\frac{\sqrt{4q\epsilon_sN_A\phi_F}}{C_{ox}}.
$$

以本課300K、$N_A=10^{16}\,\mathrm{cm^{-3}}$、$t_{ox}=10\,\mathrm{nm}$、$V_{FB}=0$算得門檻約$0.855\,\mathrm V$。這是經典定義，不是任何製程NMOS的保證數值。

選讀模型用二分法解閘壓與表面位能關係，並回代電壓殘差。它能比較累積、空乏、反轉的平衡電荷，不能直接拿來宣稱量到高頻反轉電容或實際奈米通道量子電荷。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener" aria-label="放大準靜態與高頻C–V的反轉差異"><img src="assets/figures/33.svg" alt="準靜態反轉可補充少數載子而電容回升，高頻深反轉常停留最小串聯電容。" loading="lazy"></a><figcaption>綠線由理想表面位能模型實算；黃線為高頻反轉平台示意。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「表面電荷、Poisson積分與門檻」：先問掃描、訊號頻率與少數載子供應，再解讀反轉區。接著回答：氧化層加厚、其他不變時，理想p型體NMOS門檻會如何改變？</p></div>

**練習：**氧化層加厚、其他不變時，理想p型體NMOS門檻會如何改變？

<details><summary>展開解析</summary>

氧化層面電容下降，建立同樣空乏電荷需更多閘壓，因此此模型的門檻升高。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py surface`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
