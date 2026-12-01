# Dishing、erosion與圖案密度

相同平均移除量，局部圖案仍可能出現不同的凹陷與厚度。

## 兩種參考面

Dishing常指金屬相對周圍介電層形成凹陷；erosion常指密集圖案區相對其他參考區整體降低。實際報告須確認定義、參考面與材料，不能只看到凹就混用兩個詞。

寬線、密集區、稀疏區和局部填充改變接觸與反應條件；圖案密度不只影響CMP，也可能影響沉積與蝕刻負載。dummy fill可改善某些均勻性，卻增加寄生與設計限制。

## 從厚度連到電阻

$$
R\approx\rho\frac{L}{Wt}.
$$

在電阻率和寬度固定的粗略假設下，金屬厚度由40nm降到30nm，電阻約變為原來1.33倍。真實尺寸縮小還可能改變電阻率，因此不能只靠這式完整預測。

量測應涵蓋代表線寬、密度、位置和過拋條件，再和後續接觸、互連及可靠度連結。某一開放區平坦，不代表整顆晶粒所有局部圖案合格。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/35.svg" target="_blank" rel="noopener" aria-label="放大Dishing與erosion不是同一種凹陷"><img src="assets/figures/35.svg" alt="金屬寬線中心凹陷示意dishing，密集區介電與金屬一起降低示意erosion。" loading="lazy"></a><figcaption>剖面非比例；實際量測需明列參考面、圖案密度與後清洗狀態。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「Dishing、erosion與圖案密度」：分別找比較基準面，說明圖案密度與線寬如何影響局部結果。再檢查：金屬區厚度下降，為何即使外觀仍連續也可能不合格？</p></div>

**練習：**金屬區厚度下降，為何即使外觀仍連續也可能不合格？

<details><summary>展開解析</summary>

導電截面減少會增加電阻和電流密度，還可能改變熱與可靠度；連續不等於電性裕量足夠。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
