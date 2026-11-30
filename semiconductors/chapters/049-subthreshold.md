# 次臨界電流與熱斜率

低於門檻仍有載子擴散，關閉不是數學上的零電流。

## 半對數曲線的斜率

傳統熱發射MOS的簡化次臨界關係：

$$
I_D\propto e^{V_{GS}/(mV_{th})},\qquad
S=\frac{dV_{GS}}{d\log_{10}I_D}=mV_{th}\ln10,\qquad
V_{th}=k_BT/q.
$$

為避免門檻混淆，本節以$V_{th}$標熱電壓。$m$是體因子，長通道近似常含$1+(C_{dep}+C_{it})/C_{ox}$。這裡的介面態電容只代表可跟隨相關訊號的部分，並非所有陷阱都同時回應。

300K、理想$m=1$時約$59.5\,\mathrm{mV/dec}$；$m=1.5$時約$89.3\,\mathrm{mV/dec}$。dec表示電流十倍，斜率越小代表閘壓控制電流越有效。

## 條件之外不能硬套

低汲電壓還有汲源相關因子，高汲壓可受DIBL影響；穿隧、遲滯、非穩態或其他機制的曲線不必由同一熱發射式描述。宣稱低於60mV每dec時，要交代溫度、範圍、電流正規化、掃描方向、遲滯和量測方法。

即使某一小區間斜率很漂亮，也不保證整個開關在可用電流、可靠度和功耗上優越。門檻是方便的抽取尺度，不是少數載子突然從零出現的邊界。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/37.svg" target="_blank" rel="noopener" aria-label="放大次臨界：閘壓每一decade要多少"><img src="assets/figures/37.svg" alt="300K理想熱發射MOS的次臨界電流呈半對數直線，體因子提高使斜率變差。" loading="lazy"></a><figcaption>教學式固定前因子；300K理想體因子一時，每十倍電流約需59.5毫伏。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「次臨界電流與熱斜率」：沿縱軸走一個十倍，讀出閘壓差；分辨理想熱限制與其他輸運機制。接著回答：在300K量到每十倍電流需90毫伏，簡單模型的體因子約多少？</p></div>

**練習：**在300K量到每十倍電流需90毫伏，簡單模型的體因子約多少？

<details><summary>展開解析</summary>

$m\approx90/59.5\approx1.51$。需先確認量測區段確實由相應熱發射次臨界機制主導。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
