# 歐姆接觸、穿隧與接觸電阻

線性接觸仍會耗壓；高摻雜可使障壁變薄而非必然消失。

## 低電阻接觸的不同方法

理想低障壁或足夠薄的障壁都可能得到近似線性的接觸。高摻雜縮小空乏寬度，讓載子較容易穿隧；金屬化反應與退火也影響介面。僅靠「金屬接到半導體」不能自動視為理想歐姆接觸。

$$
R_c\approx\frac{\rho_c}{A},\qquad
L_T=\sqrt{\frac{\rho_c}{R_{sh}}}.
$$

$\rho_c$是比接觸電阻，SI單位$\mathrm{\Omega m^2}$；$R_{sh}$是片電阻；$L_T$是傳輸長度。第一式只適合近似均勻垂直電流；實際平面接觸會有電流擁擠，面積增加不一定保持完全反比。

## 小尺寸接點的算例

若明列教學$\rho_c=10^{-10}\,\mathrm{\Omega m^2}$，面積$1\,\mathrm{\mu m^2}$，均勻近似接觸電阻是$100\,\Omega$。面積縮至四分之一，估計變成$400\,\Omega$。即使通道非常短，這樣的接點仍可能主導總壓降。

兩端量測包含通道、接觸與存取區；TLM或四點方法需依假設分離。非線性、溫升、障壁不均勻與尺度變化都可能破壞簡單擬合。報告接觸電阻時應列材料、偏壓、溫度、接觸尺寸與抽取方法。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/29.svg" target="_blank" rel="noopener" aria-label="放大歐姆接觸可以靠薄障壁穿隧"><img src="assets/figures/29.svg" alt="左側較寬障壁使穿隧困難，右側高摻雜把障壁變薄；線性接觸仍有有限電阻。" loading="lazy"></a><figcaption>概念障壁示意；沒有以矩形圖保證真實穿隧率或接觸電阻。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「歐姆接觸、穿隧與接觸電阻」：比較寬度而非只比較高度；解釋接觸面積與電流擁擠。接著回答：歐姆接觸是否等於零電阻？</p></div>

**練習：**歐姆接觸是否等於零電阻？

<details><summary>展開解析</summary>

不等於。歐姆通常描述相關範圍近似線性的電流電壓關係；有限接觸電阻和電流擁擠仍可能重要。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
