# 解析度、NA與焦深

短波長和高NA改善特徵尺度，也改變對焦與材料要求。

## Rayleigh尺度關係

$$
R\approx k_1\frac\lambda{NA},\qquad DOF\approx k_2\frac\lambda{NA^2},\qquad NA=n\sin\theta.
$$

$R$是指定定義的特徵尺度，$DOF$是焦深尺度，$k_1,k_2$含成像、光阻與判準；不是所有線寬或half-pitch都可不看定義直接代用。$n$是介質折射率，$\theta$是收光角尺度。

教學193nm、NA1.35、$k_1=0.35$給約50.0nm尺度；$k_2=0.5$給約53.0nm焦深。這不是用某一式保證可量產的最小線寬。

## 高NA對平坦與對焦更敏感

固定波長與係數，NA增加一倍使解析尺度減半、焦深變四分之一。表面高度、晶圓夾持、像差、對焦與曝光劑量都要配合；短波長也不會消除光阻統計與蝕刻限制。

不要將「節點名稱」直接代入此式稱為實際線寬；設計節距、圖案類型、重複曝光和尺寸定義都可能不同。圖中的曲線是透明的尺度比較，不是特定工具性能承諾。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/23.svg" target="_blank" rel="noopener" aria-label="放大解析度與焦深不能同時免費改善"><img src="assets/figures/23.svg" alt="提高數值孔徑可縮小Rayleigh特徵尺度，也使焦深按平方反比縮小。" loading="lazy"></a><figcaption>波長193奈米、解析係數0.35、焦深係數0.5為明列教學條件；不是特定線寬量產保證。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「解析度、NA與焦深」：分別讀兩個量的單位，說明平坦度與對焦為何更重要。再檢查：NA提高20%，固定其他條件時焦深約變成多少？</p></div>

**練習：**NA提高20%，固定其他條件時焦深約變成多少？

<details><summary>展開解析</summary>

變為$1/1.2^2\approx0.694$倍；解析尺度約為0.833倍。

</details>

## 選讀：可重算的模型

完整解壓程式包，在 `examples` 執行 `python run_models.py lithography`。這是明列條件的解析估計或合成資料；不是設備recipe、實際晶圓量測或製程TCAD。核心讀圖與練習不需程式。

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
