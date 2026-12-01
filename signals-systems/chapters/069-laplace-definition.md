# 雙側拉普拉斯：以指數權重擴大可分析範圍

一個完整的轉換答案包含代數式與收斂區域。

## 複變數與加權積分
令$s=\sigma+j\omega$，雙側拉普拉斯定義為
$$
X(s)=\int_{-\infty}^{\infty}x(t)e^{-st}dt
=\mathcal F\{x(t)e^{-\sigma t}\}(\omega).
$$
$\sigma$的單位與$\omega$皆為每秒；前者控制實指數加權，後者描述旋轉。對右側衰減或增長訊號，選適當$\sigma$可讓加權後積分收斂。把所有滿足收斂的$s$集合寫出來，便是ROC；通常為複平面中的垂直帶狀區域。
## 由積分推出半平面
對$x(t)=e^{-at}u(t)$、實數$a$，
$$
X(s)=\int_0^\infty e^{-(s+a)t}dt=\frac1{s+a},
\qquad\operatorname{Re}s>-a.
$$
條件讓上限的指數項趨於零。例子$a=-1$時原訊號為$e^tu(t)$，ROC在實部大於1的區域，並不包含虛軸，所以不能把$s=j\omega$直接當作其普通傅立葉轉換。
相反地，$a>0$時虛軸位於ROC內，沿虛軸取值便回到前面的CTFT。ROC不包含非可去的極點；圖中的垂直邊界不是一條可隨便算入的實線。有限支撐等特殊情況還要分析無窮遠行為，不能只靠「所有極點右邊」這句話推測每一種訊號。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/52.svg" target="_blank" rel="noopener" aria-label="放大拉普拉斯轉換的ROC是收斂條件"><img src="assets/figures/52.svg" alt="右側衰減指數的ROC位於負一實部界線右方，界線本身不包含。" loading="lazy"></a><figcaption>此圖為衰減率一的右側指數，虛線是開邊界；ROC不包含極點。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「雙側拉普拉斯：以指數權重擴大可分析範圍」：核對虛軸是否位於ROC，再決定可否取傅立葉響應。再用本節條件回答：對$e^{2t}u(t)$，代數式與ROC是什麼？</p></div>

**練習：**對$e^{2t}u(t)$，代數式與ROC是什麼？

<details><summary>展開解析</summary>

為$1/(s-2)$，ROC為$\operatorname{Re}s>2$；虛軸不在其中。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py roc`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec06/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
