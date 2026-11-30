# 累積、空乏與反轉的載子圖像

依表面電位和基板型態判斷，別只記閘壓正負。

## p型體的三段變化

相對平帶施負閘壓，表面電洞增加稱累積；施適度正閘壓，電洞被排開，固定負受體形成空乏；更正時電子逐漸增加形成反轉。三段是連續變化，不是三個互不相通的開關。

$$
n_s=n_0e^{\psi_s/V_T},\qquad p_s=p_0e^{-\psi_s/V_T}.
$$

條件是平衡Boltzmann與同材質。$n_0,p_0$是體區值，正表面電位使電子增加、電洞減少。n型體的載子角色與偏壓方向要相應反轉。

## 強反轉的常用定義

$$
\phi_F=V_T\ln(N_A/n_i),\qquad \psi_s\approx2\phi_F.
$$

$\phi_F$此處取p型體的正幅值。當$\psi_s=\phi_F$時表面接近本質；到$2\phi_F$時表面電子約等於體區多數電洞。300K、$N_A=10^{16}$、$n_i=10^{10}\,\mathrm{cm^{-3}}$得$\phi_F\approx0.357\,\mathrm V$，強反轉判準約$0.714\,\mathrm V$表面電位。

這不是閘電壓門檻本身，還缺平帶與氧化層壓降。強反轉後表面位能也不是數學上完全凍結，只是額外閘電壓更多用來增加反轉電荷。真實少數載子供應與量測速度又會影響能否及時達平衡。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大p型MOS：累積、空乏與強反轉"><img src="assets/figures/32.svg" alt="由負閘壓到正閘壓，表面先電洞累積，再空乏，最後電子反轉層。" loading="lazy"></a><figcaption>p型體的n通道案例；n型體需反轉極性與載子角色。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「累積、空乏與反轉的載子圖像」：標示各態半導體電荷的符號，說明閘極電荷與總半導體電荷平衡。接著回答：表面位能達0.714 V就能說門檻閘壓是0.714 V嗎？</p></div>

**練習：**表面位能達0.714 V就能說門檻閘壓是0.714 V嗎？

<details><summary>展開解析</summary>

不能。還要加平帶電壓與氧化層壓降；門檻通常高於這個表面位能，且取決於參數與定義。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
