# 對準、overlay與包覆預算

同一層的尺寸和兩層的相對位置，需要分別量測。

## CD與overlay不是同一誤差

CD是臨界尺寸；overlay描述不同層的相對位置。對準使用標記與模型，產品圖案實際偏移還可能受局部變形、曝光場、晶圓形貌和量測目標差異影響。

對簡化一維包覆：

$$
E_{min}\approx\frac{W_{landing}-W_{contact}}2-|\Delta x|.
$$

落點寬80nm、接點寬40nm、相對偏移8nm，最小單邊包覆約12nm；CD若也有誤差，還需把最差組合或相關統計納入。這只是幾何尺度，不等於已完成DRC或量產裕量驗證。

## 誤差預算要說是否相關

獨立隨機項可在相應統計假設下用平方和；系統偏差、相互相關與最差界限不能都用同一方式相加。平均overlay接近零，也可能同時有很大的場內或晶圓內分布。

報告要附目標、位置、方向、抽樣與統計。後續多重圖案化和自對準會減少某些相對誤差，卻增加線端、cut和邊緣位置預算，並非從此不用overlay。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener" aria-label="放大CD與overlay量的是不同誤差"><img src="assets/figures/24.svg" alt="CD是單層寬度，overlay是兩層相對位置，接觸包覆還要同時計入兩者。" loading="lazy"></a><figcaption>不同抽樣、量測目標與誤差預算；量到平均對準不代表每顆接點都包覆充足。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「對準、overlay與包覆預算」：指出線寬相同但偏移的情況，估算哪一側包覆先變小。再檢查：overlay平均為零，是否表示每個接點都在中心？</p></div>

**練習：**overlay平均為零，是否表示每個接點都在中心？

<details><summary>展開解析</summary>

不表示。正負局部偏移可能互相抵消，仍需看分布、方向和最差位置。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www.asml.com/en/technology/all-about-microchips/how-microchips-are-made)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
