# Early效應、傳輸時間與飽和儲存

直流輸出斜率和關斷變慢，來自不同的基極物理。

## 有效基寬隨偏壓改變

集基反偏增加，空乏區可向基極擴展，使有效基寬縮小、濃度梯度增加。常用局部近似：

$$
I_C\approx I_{C0}(1+V_{CE}/V_A),\qquad r_o\approx V_A/I_C.
$$

$V_A$是Early電壓幅值，需在指定區段抽取，不是崩潰耐壓。若$V_A=100\,\mathrm V$、$I_C=1\,\mathrm{mA}$，近似輸出電阻$100\,\mathrm{k\Omega}$。

## 速度需要處理儲存電荷

均勻薄基極、擴散主導的傳輸時間量級：

$$
\tau_B\approx\frac{W_B^2}{2D_n}.
$$

基寬減半可使此分量約縮成四分之一，但總延遲還有發射、集極、接面電容、基極電阻與外部負載。不能把這一項直接當成完整切換時間或唯一截止頻率。

飽和時集基也正偏，產生額外儲存；關斷需移走或復合，可能出現儲存延遲。減少過度飽和或使用相應箝位可改善，但需電路和元件條件。直流增益高不等於關斷一定快，兩者應分別驗證。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大Early效應與飽和儲存分開看"><img src="assets/figures/42.svg" alt="集極反偏縮窄有效基極提高電流，而飽和時兩接面正偏造成額外儲存。" loading="lazy"></a><figcaption>操作區依接面偏壓判定；BJT飽和與MOSFET飽和含義不同。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「Early效應、傳輸時間與飽和儲存」：對兩種情況各列出偏壓與機制，勿把大電流一律叫主動區。接著回答：Early電壓100 V是否代表這顆BJT可安全承受100 V？</p></div>

**練習：**Early電壓100 V是否代表這顆BJT可安全承受100 V？

<details><summary>展開解析</summary>

不是。Early電壓是輸出曲線外推或擬合尺度，耐壓與SOA需查各自規格。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
