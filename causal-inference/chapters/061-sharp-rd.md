# Sharp RDD：門檻附近的局部因果問題

門檻把處置規則固定下來，識別依賴門檻兩側反事實的連續性。

## 處置規則與局部極限
令running variable為$R$、門檻$c$，sharp設計有$A=\mathbf1(R\ge c)$。若兩種潛在結果的條件均值在$c$連續、資料支持和其他設計條件適當，門檻效果為
$$
\tau(c)=\lim_{r\downarrow c}\mathbb E[Y\mid R=r]
-\lim_{r\uparrow c}\mathbb E[Y\mid R=r].
$$
右極限減左極限是本課符號約定。它是門檻附近的局部目標，並不等於整個政策涵蓋族群ATE。
## 連續性與機制
若個體能精準操弄R、另一政策同時在門檻跳躍、結果量測口徑改變，可能使反事實平滑性不合理。密度或基線檢查可提供診斷，但不通過和通過的含義需結合機制；沒有單一檢定能完整證明連續性。
本課生成門檻0、真跳躍1.5、兩側曲率不同的無雜訊資料。圖顯示觀察條件曲線，不是把遠離門檻的大範圍均值差當成局部效果。有限樣本需用局部模型估極限，帶寬、核、階數與偏差處理會影響結果。
若running variable只有少數離散值、門檻附近沒有足夠支撐，通常連續近似的論證需重新評估。不要在兩個相隔很遠的分數上畫直線，就自動稱成門檻局部識別。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大RDD從門檻兩側的局部極限識別效果"><img src="assets/figures/46.svg" alt="合成結果在running variable零點有真跳躍1.5，兩側曲率不同。" loading="lazy"></a><figcaption>資料為無雜訊解析曲線；真實RDD還需連續性、無精準操弄及沒有同時跳躍干預等條件。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「Sharp RDD：門檻附近的局部因果問題」：沿兩側各自靠近門檻，區分真跳躍與遠端曲線形狀。再用本節條件回答：RDD在門檻識別的效果，可以不加假設就外推到所有遠離門檻的人嗎？</p></div>

**練習：**RDD在門檻識別的效果，可以不加假設就外推到所有遠離門檻的人嗎？

<details><summary>展開解析</summary>

不可以。局部門檻效果與全體ATE不同，外推需要額外結構或效果可移植假設。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py rd`。核心閱讀不需程式；模型、估計式、有限樣本結果與真實因果證據各自標示。

## 方法來源與適用界線

[原作者或正式方法來源](https://rdpackages.github.io/)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
