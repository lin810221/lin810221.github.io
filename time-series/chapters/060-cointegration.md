# 共整合與VECM：水準關係和短期動態

個別水準可以非平穩，但某些線性組合仍可能平穩。

## 整合與降秩表示
若$Y_t$的分量是相應的一階整合序列，而$\beta^\top Y_t$平穩，可稱有共整合關係。VECM常寫為
$$
\Delta Y_t=\alpha\beta^\top Y_{t-1}+\sum_{j=1}^{p-1}\Gamma_j\Delta Y_{t-j}+d_t+\varepsilon_t.
$$
$\beta$描述長期組合，$\alpha$描述調整，$d_t$含明列確定項。兩矩陣的尺度與正規化不唯一，不能直接以係數正負替代經濟論證。
## 秩與確定項是方法的一部分
共整合秩檢查需配合lag、常數或趨勢在內外的位置、整合階數與樣本條件；不能只看兩序列的高相關。Johansen與Engle–Granger等方法也有各自設定與限制。
專題用共同隨機漫步加平穩spread生成兩序列，故以已知DGP指定秩1，再實際擬合VECM與預測。這是用已知結構核對API和數值，不是假裝已對真實資料完成秩識別。真資料的長期均衡與介入意義仍需要背景和額外檢查。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/45.svg" target="_blank" rel="noopener" aria-label="放大共整合允許各水準不平穩而某組合平穩"><img src="assets/figures/45.svg" alt="宣告共同行走趨勢與平穩spread，兩水準共享長期關係。" loading="lazy"></a><figcaption>專題VECM秩1由合成DGP指定；沒有冒稱已從真資料確認長期均衡。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「共整合與VECM：水準關係和短期動態」：不要為了做VAR就不加條件把所有水準都視為平穩。再回答：兩個水準序列高度相關，是否就足以認定共整合？</p></div>

**練習：**兩個水準序列高度相關，是否就足以認定共整合？

<details><summary>展開解析</summary>

不足。共同趨勢可能造成假相關，需核對整合階數、平穩組合、秩、確定項與相應方法條件。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py var`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/vector_ar.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
