# 離散單位脈衝、階躍與樣本身份

索引可以是負數；陣列位置只是儲存方式，不是數學定義。

## DT基本序列

$$
\delta[n]=\begin{cases}1,&n=0,\\0,&n\ne0,\end{cases}\qquad
u[n]=\begin{cases}1,&n\ge0,\\0,&n<0.\end{cases}
$$

此處DT階躍明定零索引也為一，與CT端點約定分開。兩者有$\delta[n]=u[n]-u[n-1]$，階躍也可由從負無限到$n$的脈衝累加得到。移位脈衝$\delta[n-k]$只在$n=k$非零。

## 儲存範圍與範圍外假設

若檔案儲存$[2,1,0]$且起點負一，分別代表$x[-1]=2,x[0]=1,x[1]=0$。未儲存位置可能假設零，也可能未知或採週期延伸；這是額外條件，不能由檔案長度自動推得。DFT與線性卷積對延伸的解釋會不同。

Stem圖用點和垂直線呈現整數樣本，連線若只為視覺輔助，也不能宣稱樣本之間有唯一連續訊號。後面取樣定理是在另加帶限等條件後才談重建，不是所有數列都天然對應同一條平滑曲線。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/10.svg" target="_blank" rel="noopener" aria-label="放大離散脈衝只在一個整數位置為一"><img src="assets/figures/10.svg" alt="DT樣本用stem和圓點，沒有宣稱樣本間存在同一條連續曲線。" loading="lazy"></a><figcaption>離散單位脈衝是普通序列；不像CT Dirac以面積定義。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「離散單位脈衝、階躍與樣本身份」：定位非零索引，說明負索引仍可有定義。再用本節條件回答：三格陣列起點為負一，第二格對應哪個數學索引？</p></div>

**練習：**三格陣列起點為負一，第二格對應哪個數學索引？

<details><summary>展開解析</summary>

零索引。儲存位置從第幾格與數學索引要透過起點對應。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
