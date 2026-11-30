# 太陽電池I–V、最大功率與效率

光照建立非平衡電流；開路電壓與短路電流都不是最大輸出功率點。

## 明確定義輸出方向

忽略串並聯電阻的照光二極體，以對負載輸出電流為正：

$$
I_{out}=I_L-I_0(e^{V/(\eta V_{th})}-1),\qquad
V_{OC}=\eta V_{th}\ln(1+I_L/I_0).
$$

$I_L$是光生成收集電流尺度，$I_0$是暗二極體尺度。短路$V=0$時輸出近$I_L$；開路$I=0$時達$V_{OC}$，兩端功率都為零。

## 最大功率和填充因子

$$
P_{max}=\max_V[VI_{out}(V)],\quad
FF=\frac{P_{max}}{V_{OC}I_{SC}},\quad
\eta_{power}=\frac{P_{max}}{P_{incident}}.
$$

填充因子比較I–V矩形程度，效率比較入射光功率；分母不同。若$V_{OC}=0.7\,\mathrm V$、$I_{SC}=40\,\mathrm{mA}$、$FF=0.8$，最大功率$22.4\,\mathrm{mW}$；入射100mW時效率22.4%。這是明列算例，不是宣稱本課實作達到該性能。

串聯電阻、旁路漏電、復合、光譜、溫度與照度都改變曲線。開路電壓與準費米分離相關，但由接觸與整體損失決定可用端電壓；不能靠平衡內建勢無限取電。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/48.svg" target="_blank" rel="noopener" aria-label="放大太陽電池：光電流與輸出功率"><img src="assets/figures/48.svg" alt="光照二極體電流曲線從短路電流走到開路電壓，兩端輸出功率都為零。" loading="lazy"></a><figcaption>理想照光二極體示意；未含串並聯電阻、溫升與光譜差異。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「太陽電池I–V、最大功率與效率」：在曲線上找最大功率點，再說明FF分母與效率分母的差別。接著回答：提升Voc但Isc與FF下降時，效率一定提高嗎？</p></div>

**練習：**提升Voc但Isc與FF下降時，效率一定提高嗎？

<details><summary>展開解析</summary>

不一定。最大功率取決於三者乘積，效率還要固定入射條件比較。

</details>

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-772-compound-semiconductor-devices-spring-2003/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
