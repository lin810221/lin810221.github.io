# sinc重建：理想無限和與有限截斷的差別

連起樣本不等於已完成理想帶限重建。

## 理想重建式
對滿足取樣定理條件的帶限訊號，使用本課的歸一化$sinc$，有
$$
\operatorname{sinc}(v)=\begin{cases}\dfrac{\sin(\pi v)}{\pi v},&v\ne0,\\1,&v=0,\end{cases}
\qquad x(t)=\sum_{n=-\infty}^{\infty}x[n]\operatorname{sinc}\left(\frac{t}{T_s}-n\right).
$$
在$t=mT_s$，除了$n=m$的核為1，其餘整數位置為零，因此理想式通過所有樣本。這個插值性質依賴核的定義；若使用未歸一化的$\sin v/v$卻不調整自變數，零點位置會全部錯開。
## 有限記錄與邊界
程式只能取有限索引集合，使用
$$
\hat x(t)=\sum_{n=n_0}^{n_0+L-1}x[n]\operatorname{sinc}(f_st-n).
$$
索引起點$n_0$必須隨樣本一起保存，否則整段重建會錯位。缺少窗外樣本時，邊界附近往往誤差較大；即使保留的樣本點仍能插值，也不代表樣本之間與原訊號完全相同。有限範圍提高或加窗核可以改善某些誤差，但不能憑空補回未知資料。
例如以8Hz取樣1Hz餘弦，有限sinc和可畫出比直線連接更符合帶限假設的曲線。評估時應另看中心區與記錄兩端，並明列取用的樣本數。音訊升採樣的實務實作通常採有限多相濾波器，品質依通帶、阻帶、延遲及邊界策略決定；增加輸出點數本身不會恢復原先已混疊的成分。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/48.svg" target="_blank" rel="noopener" aria-label="放大有限sinc重建仍缺少記錄外的樣本"><img src="assets/figures/48.svg" alt="截取有限樣本的sinc和與原解析餘弦在邊緣偏離，樣本點仍可插值。" loading="lazy"></a><figcaption>未觀察尾端造成截斷誤差；增加畫圖密度不能補回未知樣本。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「sinc重建：理想無限和與有限截斷的差別」：分辨理想無限重建定理與有限資料近似。再用本節條件回答：有限sinc和在已知樣本點吻合，是否代表整段連續曲線精確？</p></div>

**練習：**有限sinc和在已知樣本點吻合，是否代表整段連續曲線精確？

<details><summary>展開解析</summary>

不代表；未知的窗外樣本仍會影響樣本之間與邊界。插值吻合和重建誤差是不同的驗證。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py reconstruction`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec21/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
