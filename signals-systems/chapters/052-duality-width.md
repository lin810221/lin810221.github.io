# 對偶、頻寬與時間集中：定義寬度才談限制

脈衝越短常需要更寬頻譜，但「寬」必須先有定義。

## 對偶與反轉
在本課CTFT約定下，若$x(t)\leftrightarrow X(\omega)$，適當解讀自變數後有
$$
X(t)\leftrightarrow2\pi x(-\omega).
$$
這是轉換的代數對稱性，不表示時間與物理頻率有相同量綱。矩形與sinc的對偶可用來理解：截斷頻譜會在時間產生延展振鈴，截斷時間會在頻譜產生旁瓣。理想磚牆低通對應無限延伸的sinc，因而不能同時具有有限脈衝長度。
## 以能量二階矩衡量寬度
令非零能量為$E$，並以能量密度定義中心$t_c$與$\omega_c$。若二階矩與所需導數存在，定義
$$
\sigma_t^2=\frac1E\int(t-t_c)^2|x(t)|^2dt,\qquad
\sigma_\omega^2=\frac1{2\pi E}\int(\omega-\omega_c)^2|X(\omega)|^2d\omega,
\qquad\sigma_t\sigma_\omega\ge\frac12.
$$
對$x(t)=e^{-t^2/(2a^2)}$，$a>0$，能量寬度分別是$a/\sqrt2$與$1/(\sqrt2a)$，恰好達到等號。這個常數屬於弧度頻率和能量標準差的約定；若換成Hz，乘積下界為$1/(4\pi)$。矩形雖有有限時間支撐，但其頻率二階矩發散，不能硬套有限寬度算例。工程上的半功率寬、第一個零點與佔用頻寬也不是同一種量，報告應明寫採哪個定義。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/35.svg" target="_blank" rel="noopener" aria-label="放大矩形脈衝與sinc頻譜的寬窄關係"><img src="assets/figures/35.svg" alt="較寬矩形有更窄主瓣與較高零頻值，不能任意把高度也規一化掉。" loading="lazy"></a><figcaption>中心矩形採幅度一，sinc在本課定義為sin(πx)除πx。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「對偶、頻寬與時間集中：定義寬度才談限制」：由第一個頻譜零點反推寬度，同時追蹤面積。再用本節條件回答：把Gaussian時間尺度放大2倍，能量標準差頻寬如何改變？</p></div>

**練習：**把Gaussian時間尺度放大2倍，能量標準差頻寬如何改變？

<details><summary>展開解析</summary>

時間寬度加倍、角頻率寬度減半，乘積維持$1/2$；這是指定Gaussian與能量二階矩的結果。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec16/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
