# FinFET與環繞閘奈米片

多面閘極改善靜電控制，但接觸、寄生與熱仍限制整體表現。

## 看剖面，先確認電流方向

平面元件主要由上方閘控制通道；FinFET以鰭片多面閘控制；GAA使閘極環繞奈米線或奈米片。橫截面通常垂直於電流方向，圖中的片寬和厚度不等於通道長。

## 幾何寬度的教學估計

$$
W_{eff,fin}\approx2H_{fin}+W_{fin},\qquad
W_{eff,sheet}\approx2(W_{sheet}+T_{sheet}).
$$

這只是理想幾何周長尺度；不同晶面、角落、量子侷限與遷移率讓真實有效導電能力不能只按周長相加。多片奈米片還有片間耦合、接觸與寄生；也不可直接當成任意片數的理想平行MOS。

例如鰭高40nm、寬8nm，幾何有效寬約88nm。若改成三面、四面控制，有助抑制汲極對源端障壁的耦合，但實際能改善多少需用相應結構模型與量測。

「節點名稱」是技術世代標籤，不是所有閘長、片厚與互連線距同時等於那個數字。比較新結構時需分開邏輯密度、電壓、性能、功耗、接觸、製程與可靠度，不能只用一張剖面宣稱全面優越。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/49.svg" target="_blank" rel="noopener" aria-label="放大平面、FinFET與GAA：閘控制幾個面"><img src="assets/figures/49.svg" alt="三種剖面由上方閘極、三面包覆到四周環繞，呈現閘極對通道靜電控制的差異。" loading="lazy"></a><figcaption>概念橫截面，非實際製程尺寸；GAA仍有接觸、寄生與熱限制。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「FinFET與環繞閘奈米片」：數出閘控制面，指出實際電流沿剖面法線流動；別把寬度當通道長。接著回答：GAA圖裡奈米片寬20 nm，能直接說通道長20 nm嗎？</p></div>

**練習：**GAA圖裡奈米片寬20 nm，能直接說通道長20 nm嗎？

<details><summary>展開解析</summary>

不能。片寬通常在垂直電流的橫截面，通道長沿電流方向，是另一個幾何量。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
