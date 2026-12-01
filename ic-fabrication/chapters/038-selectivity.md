# 選擇比、遮罩損失與過蝕預算

不同材料暴露時間不同，損失應分段計算。

## 先定義選擇比方向

$$
S_{T/U}=R_T/R_U,\qquad
t_{clear}=x_T/R_T,\qquad t_{total}=(1+f)t_{clear}.
$$

$T$為目標層，$U$為下層，$f$為過蝕比例。遮罩全程暴露，下層在當地目標清除後才暴露，理想均勻情況下：

$$
\Delta x_U\approx fx_T/S_{T/U},\qquad
\Delta x_M\approx(1+f)x_T/S_{T/M}.
$$

目標100nm、速率$1\,\mathrm{nm/s}$、過蝕20%、對下層選擇比10、對遮罩4，總時間120s，下層損失約2nm、遮罩約30nm。把下層也算120s暴露會高估，忽略局部先清除又可能低估最差點。

## 為什麼仍要額外裕量

膜厚、速率和端點都有分布，最早清除位置較早暴露下層。過蝕為清最慢區服務，代價由其他位置承受。需要同時檢查殘留、下層和遮罩，不是只把過蝕調大就萬無一失。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/29.svg" target="_blank" rel="noopener" aria-label="放大選擇比：遮罩一直消耗，下層只在露出後消耗"><img src="assets/figures/29.svg" alt="時間軸先清除目標層，再進入過蝕；遮罩暴露全程，下層僅暴露後段。" loading="lazy"></a><figcaption>選擇比定義需指明目標與對象材料；不是只有一個無方向的數字。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「選擇比、遮罩損失與過蝕預算」：分別算遮罩總損失與下層過蝕損失，勿用同一暴露時間。再檢查：過蝕20%時，下層和遮罩是否都只消耗20%的時間？</p></div>

**練習：**過蝕20%時，下層和遮罩是否都只消耗20%的時間？

<details><summary>展開解析</summary>

不是。遮罩通常全程消耗；理想下層只在清除後暴露，而實際局部時間依均勻性不同。

</details>

## 選讀：可重算的模型

完整解壓程式包，在 `examples` 執行 `python run_models.py etch`。這是明列條件的解析估計或合成資料；不是設備recipe、實際晶圓量測或製程TCAD。核心讀圖與練習不需程式。

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
