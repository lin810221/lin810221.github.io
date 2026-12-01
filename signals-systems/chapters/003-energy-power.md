# 能量、平均功率與有限記錄RMS

有限資料一定能算平方和，但原訊號的能量分類需要考慮完整時間範圍。

## 連續與離散的定義

$$
E_c=\int_{-\infty}^{\infty}|x(t)|^2dt,\qquad
E_d=\sum_{n=-\infty}^{\infty}|x[n]|^2.
$$

有限能量訊號通常有零長時間平均功率；持續非零正弦則有無限能量但有限平均功率。以對稱時間平均定義CT功率：

$$
P_c=\lim_{T\to\infty}\frac1{2T}\int_{-T}^{T}|x(t)|^2dt.
$$

DT的對應定義為
$$
P_d=\lim_{N\to\infty}\frac1{2N+1}\sum_{n=-N}^{N}|x[n]|^2.
$$
若極限不存在，不能硬分成一個固定平均功率。這裡的平方量是訊號尺度；要變成實際瓦數，還需電阻等物理關係。

## 有限窗口的計算

對$M>0$個樣本，$RMS=\sqrt{\sum |x[n]|^2/M}$。序列$[1,2,1]$的平方和6、RMS為$\sqrt2$，這描述該記錄，不證明記錄外是否持續。幅度2的持續餘弦平均平方為2，但有限短窗口依相位和長度可不同。

複數用模平方，不能直接平方後保留虛部。換觀察長度時要分清總能量與每點平均；Parseval後面會用同一個約定把這些值搬到頻域核對。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/03.svg" target="_blank" rel="noopener" aria-label="放大有限能量與非零平均功率是不同分類"><img src="assets/figures/03.svg" alt="衰減脈衝能量累積趨於有限；持續正弦的能量隨觀察時間增長。" loading="lazy"></a><figcaption>持續正弦示平均增長尺度，不代表每一個短窗口能量精確等於半倍時長。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「能量、平均功率與有限記錄RMS」：分辨有限記錄的平方和與原訊號無限時間的能量或平均功率。再用本節條件回答：有限檔案的平方和是有限，就能宣布原來持續正弦是能量訊號嗎？</p></div>

**練習：**有限檔案的平方和是有限，就能宣布原來持續正弦是能量訊號嗎？

<details><summary>展開解析</summary>

不能。有限記錄和原無限時間訊號不同；持續非零正弦的總能量無限，但平均功率有限。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py energy`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
