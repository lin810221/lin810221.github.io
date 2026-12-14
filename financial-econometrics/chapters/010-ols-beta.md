# 市場因子與最小平方法

拆開截距、因子暴險和殘差。

## 核心概念

市場因子回歸用同期間配對資料估計股票對市場的平均線性反應。可使用超額報酬，也可在明示口徑下使用原始報酬。負 beta 表示樣本線性反向敏感度，截距會受到因子涵蓋與樣本選擇影響。

## 定義與算例

$$
\hat\beta=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\quad \hat\alpha=\bar y-\hat\beta\bar x,\quad \hat\varepsilon_i=y_i-\hat\alpha-\hat\beta x_i
$$

$x_i$ 因子與 $y_i$ 資產報酬同頻且已對齊，$n\ge3$，因子變異為正。若 $y_i=0.001+1.2x_i$，估得 $\beta=1.2$、$\alpha=0.001$。這是同期間報酬線性模型，$\alpha$ 單位為每期報酬。

## 判讀與限制

先畫散點與殘差，理解極端日期對估計的影響。加入多因子後，係數是控制其他因子的條件斜率。高度共線會使個別係數不穩，即使整體擬合看似良好。

## 操作與核對

畫市場報酬對股票報酬的散點，將某一天的遠端市場報酬標色。先用全部資料估斜率，再把該點改為待確認，輸出保留與排除待確認觀測兩組敏感度。尾端點可以提供有價值的暴險資訊，也可能是錯價；任何移除都要有查核依據。最後用訓練期係數預測其他時段並檢查殘差。

最後附估計期間和觀測數，註明用原始報酬還是超額報酬。至少提供一種替代因子或子期間，寫下斜率、剩餘風險和推論何處改變，以及有沒有共同資料錯誤。

## 圖解與練習

<figure class="risk-figure"><a href="assets/figures/04.svg"><img src="assets/figures/04.svg" alt="散點圍繞正斜率，垂直距離是模型殘差。" loading="lazy"></a><figcaption>訓練估計需真有因子變化，樣本外另檢查係數穩定。</figcaption></figure>

指出同一因子值仍有不同資產報酬的原因。 市場因子整段常數時能否估 beta？

<details><summary>展開解析</summary>

不能。分母為零，缺乏因子變化來辨認斜率。

</details>

## 原始來源

[Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)。因子、頻率與資料版本的官方研究資料範例。案例使用原創合成因子。

接著讀 [因子風險與個別風險](#011-factor-variance)。預測拆解要看殘差是否仍與因子相依。
