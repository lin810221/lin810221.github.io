# 時序、取樣窗口與Shmoo

測試點不是只有電壓大小，還包含刺激何時改變、資料何時被觀察。

## 邊緣和取樣的相對位置

數位測試需要定義驅動電平、邊緣、取樣時間、時脈和期望值。Setup、hold、傳播延遲與抖動決定可用窗口，治具和封裝延遲也會進入實際端點條件。測試機設定的時間，不能在沒有校準與路徑資訊下當成DUT pad的精確時間。

對簡化取樣窗：

$$
W_{usable}\approx T_{available}-t_{setup}-t_{hold}-U.
$$

$T_{available}$是明列資料穩定區間，$U$是已定義的總不確定預算；不確定項是否相關要另外處理。假設穩定區間1奈秒、setup與hold各0.15奈秒、額外預算0.1奈秒，可用尺度約0.6奈秒；不是實際高速介面完整時序驗證。

## 掃描條件要保留軸和規則

Shmoo常掃電壓、頻率、相位或其他條件，呈現pass／fail區。需要記錄每點的向量、溫度、等待與判定；測試順序與熱歷史也可能影響結果。邊界改變可以提示電源、時序或接觸問題，但形狀不能唯一決定根因。

練習把某一fail點放回激勵與取樣圖，說明它在哪個條件失敗，再安排能區分接面溫度、電源和時序的對照。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大時序視窗要同時定義刺激與取樣"><img src="assets/figures/42.svg" alt="時脈、資料轉換與取樣窗口對齊，邊界附近有setup／hold限制。" loading="lazy"></a><figcaption>示意邊緣與取樣；沒有宣稱已跑高速ATE或實際眼圖。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「時序、取樣窗口與Shmoo」：移動取樣點，說明功能相同為何在不同時序條件結果不同。再用本節條件回答：Shmoo在低電壓高頻區fail，就足以證明唯一原因是晶體管太慢嗎？</p></div>

**練習：**Shmoo在低電壓高頻區fail，就足以證明唯一原因是晶體管太慢嗎？

<details><summary>展開解析</summary>

不足。還要排除供電壓降、時序校準、溫度、治具與接觸，並核對向量和判定。

</details>

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.teradyne.com/test-cell-solutions/)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
