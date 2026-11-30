# 偏壓、接面電容與C–V摻雜判讀

反偏擴大空乏區；小訊號電容量的是電荷對電壓的變化。

## 每面積電容

$$
C_j/A=\frac{\epsilon_s}{W},\qquad
(C_j/A)^{-2}=\frac{2(V_{bi}-V_A)}{q\epsilon_sN_{eff}},\quad
N_{eff}=\frac{N_AN_D}{N_A+N_D}.
$$

這是理想突變接面、空乏近似的小訊號結果，未含正偏少數載子擴散電容、串聯電阻與介面陷阱。以總電容作圖時還需把面積平方因素放進式子，不能直接用面電容斜率公式。

## 算例與反算界線

零偏壓$W\approx0.332\,\mathrm{\mu m}$時，面電容約$3.12\times10^{-4}\,\mathrm{F/m^2}$，即$31.2\,\mathrm{nF/cm^2}$。若面積$100\,\mathrm{\mu m^2}$，總量約$31.2\,\mathrm{fF}$。反偏後寬度增加，電容降低。

在理想單邊接面，反偏變數下的倒電容平方斜率可估低摻雜側濃度。必須先明確電壓正負、面積、量測頻率、寄生與接面幾何；非均勻摻雜、邊緣、深能階和漏電會使簡單直線解讀失效。

若反偏電壓定義為正的$V_R$，把所有$V_{bi}-V_A$改寫成$V_{bi}+V_R$。兩套符號都可用，混用才會把寬度趨勢算反。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener" aria-label="放大反偏擴大空乏區並降低接面電容"><img src="assets/figures/24.svg" alt="反偏越強，空乏寬度增加而每面積電容下降，正偏接近內建障壁時此近似失效。" loading="lazy"></a><figcaption>理想突變接面、固定摻雜與未崩潰；不包含正偏擴散電容。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「偏壓、接面電容與C–V摻雜判讀」：指出偏壓正負約定；以面積乘回總電容。接著回答：反偏增加時量到電容反而急升，能直接用理想式解釋為空乏變窄嗎？</p></div>

**練習：**反偏增加時量到電容反而急升，能直接用理想式解釋為空乏變窄嗎？

<details><summary>展開解析</summary>

不能。先查偏壓定義、崩潰、漏電、頻率、串聯電阻與寄生；理想未崩潰空乏接面的反偏趨勢應為電容下降。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
