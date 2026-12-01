# 用DTFT求穩態響應與共軛對稱

複指數是LTI的特徵輸入，真實餘弦需要合併正負頻率。

## 特徵函數的推導
對絕對可和的脈衝響應$h$，輸入$x[n]=e^{j\Omega_0n}$，由卷積可得
$$
y[n]=\sum_kh[k]e^{j\Omega_0(n-k)}
=H(e^{j\Omega_0})e^{j\Omega_0n}.
$$
這個輸入是從負無窮開始存在的複指數，不包含某時刻才開啟的暫態。如果改成乘上單位階躍，起始時的輸出一般還有自然響應；等它衰減後才能使用穩態說法。
## 實數餘弦的增益與相位
若$h$為實數，則$H(e^{-j\Omega})=H(e^{j\Omega})^*$。因此
$$
x[n]=A\cos(\Omega_0n+\theta)
\Longrightarrow y[n]=A|H(e^{j\Omega_0})|
\cos(\Omega_0n+\theta+\arg H(e^{j\Omega_0})).
$$
例如$h=[1/2,1/2]$，在$\Omega_0=\pi/2$有$H=(1-j)/2$，輸出幅度乘$1/\sqrt2$、相位落後$\pi/4$。在$\Omega_0=\pi$，輸出為零，此時相位沒有唯一意義。這個結果也能直接把相鄰兩個輸入樣本平均驗算。
對一般絕對可和輸入，完整頻域關係為$Y=XH$。頻率相乘並不表示任何有限DFT直接相乘都等於完整線性卷積；後者有週期延拓與補零要求。先確認分析對象是無限序列、有限記錄，還是週期序列，再選適合的轉換。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/50.svg" target="_blank" rel="noopener" aria-label="放大LTI濾波在頻域逐頻率相乘"><img src="assets/figures/50.svg" alt="輸入頻譜乘上系統響應後，輸出不同頻率有不同幅度與相位。" loading="lazy"></a><figcaption>這是LTI零狀態關係；非線性、時間變動或非零初始總響應不能直接套用。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「用DTFT求穩態響應與共軛對稱」：指出輸入和系統各自定義，零初始與穩定條件也要保留。再用本節條件回答：平均濾波器能把奈奎斯特交替序列完全消掉嗎？</p></div>

**練習：**平均濾波器能把奈奎斯特交替序列完全消掉嗎？

<details><summary>展開解析</summary>

對從全時間存在的$(-1)^n$可以；相鄰樣本和為零。有限記錄或開啟瞬間仍會有邊界樣本。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec17/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
