# 金屬半導體接觸與Schottky障壁

接點不是理所當然的導線；它也可能控制整個元件電流。

## 功函數與電子親和力

理想、無釘扎的n型接觸，若功函數與親和力均以能量表示：

$$
\Phi_{Bn}=\Phi_M-\chi,\qquad
qV_{bi}=\Phi_{Bn}-(E_C-E_F)_{bulk}.
$$

$\Phi_M$是金屬功函數，$\chi$是半導體電子親和力，$\Phi_{Bn}$是電子障壁能量。若以伏特表示障壁高度，需把相應能量除以$q$；不能在同式混用伏特與電子伏特而不說明。

障壁高度與半導體內部彎曲不同：前者相對金屬費米能階到介面導帶，後者還扣掉體區導帶與費米的差。譬如理想障壁$0.8\,\mathrm{eV}$、體區差$0.2\,\mathrm{eV}$，彎曲約對應$0.6\,\mathrm V$。

## 真實介面與釘扎

界面態、反應層、氧化與偶極可使障壁不隨金屬功函數單純線性改變。熱發射電流常對障壁呈強指數依賴，少量不均勻也可能主導總電流。只按金屬名稱選一個理想值，不能保證接點行為。

Schottky元件常以多數載子輸運為主，少數儲存通常較小，但仍有接面電容、漏電、寄生與實際恢復波形。不能把「多數載子」讀成沒有任何動態限制。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/28.svg" target="_blank" rel="noopener" aria-label="放大Schottky接觸：理想功函數與真實介面"><img src="assets/figures/28.svg" alt="金屬區只標費米能階，右側n型半導體導帶在介面較高，往體區下降；電子障壁與體區能帶彎曲分開。" loading="lazy"></a><figcaption>同一接觸需定義真空能階、金屬功函數、電子親和力與EF。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「金屬半導體接觸與Schottky障壁」：區分電子障壁高度與半導體內建彎曲，勿將兩者混成同一電壓。接著回答：障壁0.7 eV就代表所有接點正偏必須0.7 V才有電流嗎？</p></div>

**練習：**障壁0.7 eV就代表所有接點正偏必須0.7 V才有電流嗎？

<details><summary>展開解析</summary>

不是。熱統計、偏壓分配、面積與機制決定連續的電流曲線，障壁能量不是硬開關電壓。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
