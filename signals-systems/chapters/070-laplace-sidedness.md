# 相同代數式、不同訊號：左右側由ROC決定

不要把有理式單獨當成唯一的時域答案。

## 右側與左側的兩個積分
對實數$a>0$，右側訊號有
$$
e^{-at}u(t)\longleftrightarrow\frac1{s+a},\qquad\operatorname{Re}s>-a.
$$
另一方面，取左側且帶負號的訊號，直接積分得到
$$
-e^{-at}u(-t)\longleftrightarrow\frac1{s+a},\qquad\operatorname{Re}s<-a.
$$
負號不能漏掉。兩個訊號在不同時間方向存在，加權收斂的條件也相反；同一個有理式並未保存這個選擇，必須與ROC一起記錄。階躍在單一點的取值不影響此普通積分結論。
## 用穩定性分辨
右側指數在正時間衰減且絕對可積，所以虛軸落在ROC內；左側版本在負無窮處增長，虛軸不在ROC內，也不是BIBO穩定系統的普通脈衝響應。若把極點放到正實軸，反而可能由左側ROC得到穩定但非因果系統。因此「極點在哪裡」必須配合支撐，不能跳過因果假設。
以$a=2$、$s=0$為例，右側積分等於$1/2$；左側積分發散，即使代數式在0的數值也等於$1/2$。程式的ROC示範會對不在開半平面內的輸入明確拒絕，而不是回傳一個看似合理的數值。這個驗證練習能訓練你把解析延拓的有理函數，與原積分真正收斂的區域分開。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/53.svg" target="_blank" rel="noopener" aria-label="放大同一代數式，左右側支撐不同"><img src="assets/figures/53.svg" alt="相同有理式依ROC可以代表右側衰減或左側成長的不同訊號。" loading="lazy"></a><figcaption>左側例子使用負號，使代數式與右側相同；兩者時域支撐和穩定性不同。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「相同代數式、不同訊號：左右側由ROC決定」：說明為何只給一個分式不足以唯一決定雙側反轉換。再用本節條件回答：已知$X(s)=1/(s+2)$但沒有ROC，能唯一判斷時域嗎？</p></div>

**練習：**已知$X(s)=1/(s+2)$但沒有ROC，能唯一判斷時域嗎？

<details><summary>展開解析</summary>

不能；至少有右側與帶負號的左側兩種解，分別對應極點右側和左側ROC。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py roc`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec06/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
