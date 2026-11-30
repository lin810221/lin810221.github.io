# 小訊號、擴散電容與反向恢復

直流曲線只是一部分；注入電荷讓二極體具有時間記憶。

## 工作點附近的電導

$$
g_d=\frac{dI}{dV}\approx\frac{I}{\eta V_T},\qquad r_d=1/g_d.
$$

需正偏電流遠大於飽和值且操作區適用。300K、$I=1\,\mathrm{mA}$、$\eta=1$時，小訊號電阻約$25.9\,\Omega$；這不是直流$V/I$，也不含封裝和體串聯電阻。

## 儲存電荷與擴散電容

在簡化低注入電荷控制模型：

$$
Q_{stored}\approx\tau_F I,\qquad
C_{diff}=\frac{dQ_{stored}}{dV}\approx\tau_F g_d.
$$

$\tau_F$是此模型的有效輸運／儲存時間，不能任意等同所有區域同一壽命。若$\tau_F=1\,\mathrm{\mu s}$，上例擴散電容約$38.7\,\mathrm{nF}$，可能遠大於小接面的反偏空乏電容。

關斷時必須移走過剩載子，反向電流與電路波形共同決定恢復。單靠直流Shockley式無法預測儲存時間、尖峰與恢復電荷；需要暫態模型與外部電路。

接面電容來自空乏邊界移動，擴散電容來自少數載子儲存。兩者偏壓與頻率依賴不同；看到電容變大，必須先知道量測條件，而不是都解釋為空乏區變窄。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/27.svg" target="_blank" rel="noopener" aria-label="放大儲存電荷讓二極體具有記憶"><img src="assets/figures/27.svg" alt="正偏注入少數載子形成儲存電荷，反向切換先移走電荷才恢復阻擋。" loading="lazy"></a><figcaption>此圖為機制；未由穩態Shockley式預測實際恢復波形。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「小訊號、擴散電容與反向恢復」：分開接面空乏電容與擴散儲存，說明切換時間依原工作點而異。接著回答：將反向電流加大，是否一定讓所有二極體都按比例縮短恢復時間？</p></div>

**練習：**將反向電流加大，是否一定讓所有二極體都按比例縮短恢復時間？

<details><summary>展開解析</summary>

不能。儲存電荷、復合、外部電感與驅動波形共同影響，簡化電荷移除估計只在明列條件下有效。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
