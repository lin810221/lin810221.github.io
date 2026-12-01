# 極點、零點與ROC：代數結構如何約束時間行為

極點提示自然模式，ROC選擇支撐與收斂。

## 有理式的根與例子
若$H(s)=B(s)/A(s)$且已約去公共因子，分子根是零點，分母根是極點。例如
$$
H(s)=\frac{s+3}{(s+1)(s+2)}
=\frac2{s+1}-\frac1{s+2}.
$$
極點在負1、負2，零點在負3。若指定因果系統，ROC在最右極點右方，得到$h(t)=(2e^{-t}-e^{-2t})u(t)$。同一式若取其他允許ROC，則會包含左側成分，不能維持同一個時域答案。
## 可能的收斂帶與頻率響應
此例的三個候選ROC為
$$
\operatorname{Re}s>-1,\qquad -2<\operatorname{Re}s<-1,\qquad\operatorname{Re}s<-2.
$$
只有第一個包含虛軸，因此只有它對應絕對可積脈衝響應的BIBO穩定實現。對真有理、普通指數組合，ROC是極點分隔出的垂直帶，不能穿過未消除極點。零點則影響哪些頻率或複指數被抑制，但不會單獨決定ROC。
畫極零圖時要同時標上軸、實部與虛部單位、極點叉號、零點圓圈與陰影區域。只畫叉號卻不寫因果性，仍不是完整系統描述。公共因子相消還涉及內部狀態：簡化的輸入輸出有理式可能看不見某個內部模式，後面會另外討論，不能只靠約分後的圖判斷所有實現都安全穩定。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/54.svg" target="_blank" rel="noopener" aria-label="放大連續極點的實部與虛部對應模式"><img src="assets/figures/54.svg" alt="左半平面的共軛極點對應衰減振盪，右半平面對應成長模式。" loading="lazy"></a><figcaption>對因果適當有理零狀態模型，左半平面極點支持BIBO；仍需檢查相消與實作。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「極點、零點與ROC：代數結構如何約束時間行為」：區分極點圖的複平面位置與時域波形。再用本節條件回答：兩個負實極點是否無條件代表BIBO穩定？</p></div>

**練習：**兩個負實極點是否無條件代表BIBO穩定？

<details><summary>展開解析</summary>

需要ROC包含虛軸；若另外已知因果且真有理，負實部極點才可推出該輸入輸出系統穩定。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec06/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
