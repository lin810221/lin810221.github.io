# PN接面形成與內建電位

多數載子初始擴散留下固定離子，直到內建場建立平衡。

## 接觸前後的改變

p與n區連成同材質接面後，電子由n往p擴散，電洞反向擴散，接面附近留下正施體與負受體。內建場由n往p，阻止進一步淨擴散；最後共同費米能階水平。

$$
V_{bi}=V_T\ln\frac{N_AN_D}{n_i^2}.
$$

條件是同質接面、熱平衡、非簡併、完全游離，且兩側遠端準中性。$N_A,N_D,n_i$必須同一濃度單位；比值無因次。若一側接近本質，需用精確電中性濃度修正遠端電位。

## 教學數值

300K、$N_A=10^{16}$、$N_D=10^{17}$、$n_i=10^{10}\,\mathrm{cm^{-3}}$，得$V_{bi}\approx0.774\,\mathrm V$。這是內部p到n的電位上升；導帶則下降約$0.774\,\mathrm{eV}$。

若用電表接到兩個外部接觸，完整迴路還包含接觸勢與電化學勢，熱平衡下不能把內建電位當成可持續供電的端電壓。光伏電壓來自光照建立的非平衡，機制不同。

摻雜十倍只使對數增加，不使內建電位十倍。高摻雜再提高時需先查簡併與能隙窄化，不可沿入門式無限外推。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/22.svg" target="_blank" rel="noopener" aria-label="放大空乏區電荷：兩側總量相等"><img src="assets/figures/22.svg" alt="左p側固定負受體較寬，右n側固定正施體較窄，濃度較高的一側空乏較窄。" loading="lazy"></a><figcaption>p側受體為每立方厘米十的十六次方、n側施體為其十倍；空乏近似忽略區內可動載子。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「PN接面形成與內建電位」：比較面積而非只比較高度；在界面兩側驗算電中性。接著回答：把ND提高十倍，300K下內建電位約增加多少？</p></div>

**練習：**把ND提高十倍，300K下內建電位約增加多少？

<details><summary>展開解析</summary>

在原近似仍成立時，增加$V_T\ln10\approx59.5\,\mathrm{mV}$。不是增加十倍。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py pn`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
