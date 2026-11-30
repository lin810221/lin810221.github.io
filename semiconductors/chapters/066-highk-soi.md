# 高介電金屬閘、EOT與薄體SOI

不同技術分別改善電容、功函數與體靜電，常可組合使用。

## 等效氧化層厚度

$$
EOT=t_{hk}\frac{\epsilon_{SiO_2}}{\epsilon_{hk}},\qquad
C_{stack}^{-1}=\sum_i\frac{t_i}{\epsilon_i}.
$$

第一式是單一理想高介電層對二氧化矽的電容等效；第二式考慮串聯層，均以每面積量表示。EOT不是實體厚度，也不自動包含量子電容與介面陷阱的所有效果。

介電常數20、實體厚度5nm的理想高介電層，EOT約0.975nm。若另有0.5nm 二氧化矽介面層，總EOT約1.475nm，不能忽略薄介面層就聲稱保有相同電容。

## 金屬閘與SOI

金屬閘可調工作函數並避免多晶矽閘耗盡的部分問題；實際閘極晶粒與介面仍影響門檻變異。SOI以絕緣層隔開薄體與基板，改變接面寄生、體控制與熱路徑；完全空乏與部分空乏結構不能混為一談。

薄體改善靜電，但可能增加自熱與量子侷限。高介電材料減少某些穿隧代價，也可能引入遠端散射、陷阱與可靠度問題。每項技術都應連回它解決的機制與新增取捨。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/50.svg" target="_blank" rel="noopener" aria-label="放大高介電、金屬閘與SOI各解決不同問題"><img src="assets/figures/50.svg" alt="高介電以較厚實體層保持電容，金屬閘調功函數，SOI改變體與接面耦合。" loading="lazy"></a><figcaption>不把三種技術當作互斥世代；實際材料參數要查製程與量測。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「高介電金屬閘、EOT與薄體SOI」：將每個結構連回對應機制，指出EOT不是實際厚度。接著回答：EOT一樣的兩個閘堆疊，漏電與可靠度一定一樣嗎？</p></div>

**練習：**EOT一樣的兩個閘堆疊，漏電與可靠度一定一樣嗎？

<details><summary>展開解析</summary>

不一定。實體厚度、障壁、材料、陷阱、介面和製程不同，即使靜電電容等效，輸運與可靠度仍可能不同。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
