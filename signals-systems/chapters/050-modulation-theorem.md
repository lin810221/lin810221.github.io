# 調變、卷積與乘積：兩個域之間的交換

記住轉換約定，才不會漏掉乘積定理的比例。

## 卷積為何變乘法
對可交換積分次序的訊號，例如兩個絕對可積函數，CT卷積定理是
$$
y(t)=(x*h)(t)\quad\Longrightarrow\quad Y(\omega)=X(\omega)H(\omega).
$$
把卷積積分代入轉換，再令$v=t-\tau$，便能分離成兩個獨立積分。這是LTI系統在頻域可逐頻率計算的原因；不是所有非線性或時變系統都能用一個固定$H$描述。
## 時間相乘與頻譜搬移
在本課正向不縮放、反向除以$2\pi$的約定下，乘積定理為
$$
\mathcal F\{x(t)g(t)\}=\frac1{2\pi}(X*G)(\omega),\qquad
\mathcal F\{x(t)e^{j\omega_ct}\}=X(\omega-\omega_c).
$$
因此實數餘弦調變產生兩份各半的頻譜：
$$
x(t)\cos(\omega_ct)\leftrightarrow
\frac12X(\omega-\omega_c)+\frac12X(\omega+\omega_c).
$$
例如基頻支撐在正負100弧度每秒、載波1000弧度每秒，兩份副本分別落在900至1100及負1100至負900。頻譜搬移不會自動壓縮頻寬；若兩份重疊，接收時必須另外分析能否分離。實數訊號的負頻率也有意義：它保存與正頻率共軛的相位資訊，不是可以直接刪掉的多餘區域。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/38.svg" target="_blank" rel="noopener" aria-label="放大乘上複指數會平移頻譜"><img src="assets/figures/38.svg" alt="基頻脈衝頻譜平移到較高頻，實餘弦調變則有兩個平移副本。" loading="lazy"></a><figcaption>此圖以高斯包絡作解析示意，調變公式的比例需依選定轉換約定。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「調變、卷積與乘積：兩個域之間的交換」：分辨複指數單向平移與餘弦雙側平移的半倍係數。再用本節條件回答：時間相乘的轉換為何不是直接把兩個頻譜相乘？</p></div>

**練習：**時間相乘的轉換為何不是直接把兩個頻譜相乘？

<details><summary>展開解析</summary>

直接頻域相乘對應時間卷積；時間乘積對應頻域卷積，且本課需乘$1/(2\pi)$。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec16/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
