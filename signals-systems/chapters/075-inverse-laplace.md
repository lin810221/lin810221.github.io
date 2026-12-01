# 反拉氏、重根與共軛模式：用時域再驗算

部分分式處理代數，ROC處理左右側。

## 簡單極點與因果反變換
指定因果ROC後，常見對應為
$$
\frac{A}{s-p}\longleftrightarrow A e^{pt}u(t),\qquad
\frac{A}{(s-p)^m}\longleftrightarrow\frac{A t^{m-1}}{(m-1)!}e^{pt}u(t).
$$
重根會多出時間多項式，不是把相同指數重複寫幾次。例子$1/(s+1)^2$的因果響應是$t e^{-t}u(t)$，起始值為零、先升後降，與$e^{-t}$形狀不同。
## 共軛極點與實數振盪
對實係數模型，共軛極點組合成衰減正弦。若$\alpha>0$，則
$$
\frac{s+\alpha}{(s+\alpha)^2+\beta^2}\longleftrightarrow e^{-\alpha t}\cos(\beta t)u(t),
\qquad
\frac{\beta}{(s+\alpha)^2+\beta^2}\longleftrightarrow e^{-\alpha t}\sin(\beta t)u(t).
$$
指數包絡由實部決定，振盪角頻率由虛部決定。若$\beta=0$，第二式退化為零，不能拿它處理重根而不重新推導。對不穩定極點，公式仍可有拉氏意義，但ROC必須在更右側，不能自動宣稱有普通傅立葉轉換。
部分分式算完後，應重組驗證分子、檢查時間支撐，再代回方程或與已知卷積解析式比較。若只驗證代數分式相等，還沒有驗證ROC；若只用數值積分比對有限幾點，也不能取代原本的收斂條件。這三種證據各自處理不同錯誤。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/57.svg" target="_blank" rel="noopener" aria-label="放大階躍響應的暫態與穩態要檢查極點"><img src="assets/figures/57.svg" alt="一階、重複極點與欠阻尼的單位DC響應形狀不同。" loading="lazy"></a><figcaption>最後一式為明列穩定共軛極點的解析示意；不同DC增益需另縮放。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「反拉氏、重根與共軛模式：用時域再驗算」：辨認超越、衰減與最終值定理所需條件。再用本節條件回答：因果$1/(s+2)^2$的脈衝響應為何？</p></div>

**練習：**因果$1/(s+2)^2$的脈衝響應為何？

<details><summary>展開解析</summary>

為$t e^{-2t}u(t)$，ROC是$\operatorname{Re}s>-2$。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec06/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
