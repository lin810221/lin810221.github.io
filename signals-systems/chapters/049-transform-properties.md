# 平移、伸縮與微分：先檢查轉換條件

時移改變相位，伸縮同時改變頻率軸與振幅比例。

## 平移與伸縮的正確比例
使用前章的CTFT約定，若$x(t)\leftrightarrow X(\omega)$，且$a\ne0$，則
$$
x(t-t_0)\leftrightarrow e^{-j\omega t_0}X(\omega),\qquad
x(at)\leftrightarrow \frac1{|a|}X\!\left(\frac\omega a\right).
$$
時間$t_0$用秒，$\omega$用弧度每秒，因此相位$\omega t_0$無量綱。絕對值來自積分變數替換；即使反轉時間，也不能留下負的面積比例。對$y(t)=x(2t-4)$，先改寫成$x(2(t-2))$，所以頻譜為$\tfrac12e^{-j2\omega}X(\omega/2)$。不要把括號內的4秒直接當成最後延遲。
## 微分與邊界
當$x$可微、導數與原函數滿足積分及無窮遠邊界條件時，分部積分得到
$$
\mathcal F\{x'(t)\}=j\omega X(\omega),\qquad
\mathcal F\{t x(t)\}=j\frac{dX}{d\omega}.
$$
第二式需要足夠的可積性，才能交換微分和積分。若$x$有跳躍，導數要加入對應的Dirac脈衝；例如$e^{-at}u(t)$的分布導數是$\delta(t)-ae^{-at}u(t)$，其轉換為$1-a/(a+j\omega)$，正好等於$j\omega/(a+j\omega)$。漏掉脈衝便會少掉整個常數項。性質提供快速驗算，但不能取代存在條件；不收斂的普通積分不能靠代數形式宣稱已經成立。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/37.svg" target="_blank" rel="noopener" aria-label="放大時間延遲改變相位，不改變頻譜模長"><img src="assets/figures/37.svg" alt="相同幅度頻譜搭配線性相位，延遲量從相位斜率辨識。" loading="lazy"></a><figcaption>此為純延遲相位，模長恆一；不是所有濾波器相位都線性。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「平移、伸縮與微分：先檢查轉換條件」：核對延遲符號與角頻率單位，指出模長零處相位未定義。再用本節條件回答：把矩形脈衝向右移3秒，幅度頻譜會改變嗎？</p></div>

**練習：**把矩形脈衝向右移3秒，幅度頻譜會改變嗎？

<details><summary>展開解析</summary>

不變；乘上的$e^{-j3\omega}$模長為1，相位增加線性斜率。此敘述不包含截斷或另外加窗。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec16/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
