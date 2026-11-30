# BJT為何不是兩顆分離二極體

兩接面共享薄基極，使注入載子能被另一接面收集。

## NPN主動區的偏壓

發射基極正偏，集極基極反偏。高摻雜發射區向薄基極注入電子，少部分在基極復合，多數擴散到集極邊界，再被反偏場收集。基極電流包含反向注入和復合等成分。

$$
\alpha_F=\gamma_E\alpha_T,\qquad
\beta_F=\frac{\alpha_F}{1-\alpha_F}.
$$

$\gamma_E$是發射效率，$\alpha_T$是基極傳輸因子。兩者都接近一時，才有高共射增益；不能只靠基極很薄就保證高增益。

若$\gamma_E=0.995$、$\alpha_T=0.995$，$\alpha_F\approx0.9900$，$\beta_F\approx99.3$。兩個看似只有0.5%的損失，相加後已明顯影響增益。提高發射摻雜還涉及能隙窄化、復合和製程限制。

兩顆分離二極體沒有共同的短距離少數載子輸運區，因此不能用外部導線把它們接起來就重現晶體管作用。等效符號有兩接面，不代表物理機制就是兩個互不耦合的整流元件。

PNP的載子角色和偏壓反向，但相同守恆與注入概念仍適用。實際電子電洞遷移率與結構可不同，不能保證對稱性能。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大NPN：兩個接面共享薄基極"><img src="assets/figures/40.svg" alt="n型發射極、薄p型基極與n型集極相連，電子注入後穿越基極被集極收集。" loading="lazy"></a><figcaption>主動區的機制示意；傳統集電電流方向與電子移動相反。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「BJT為何不是兩顆分離二極體」：指出正偏EB與反偏CB，再說明為何兩顆分離二極體不能替代共享基極。接著回答：把α從0.98提高到0.99，β如何變？</p></div>

**練習：**把α從0.98提高到0.99，β如何變？

<details><summary>展開解析</summary>

由49提高到99；接近一時的小傳輸損失差，會放大成明顯共射增益差。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py bjt`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
