# 串聯RLC共振、品質因數與帶寬

共振取決於觀測量；電流峰值和電容電壓峰值不必同頻。

## 串聯電流共振

對串聯RLC，總阻抗為 $R+j(\omega L-1/\omega C)$。電流幅值在電抗抵消時最大：

$$\omega_0=\frac1{\sqrt{LC}},\qquad Q=\frac{\omega_0L}{R},\qquad\Delta\omega=\frac RL=\frac{\omega_0}Q.$$

帶寬定義為固定來源下電阻平均功率降至峰值一半的兩頻率之差。品質因數和時間阻尼比在此拓撲滿足 $Q=1/(2\zeta)$。

## 固定算例

十毫亨、一百微法、四歐姆，角頻率一千、品質因數二點五、角頻率帶寬四百每秒；一般頻率帶寬約六十三點六六赫茲。共振時來源只看到四歐姆，但單顆電感和電容電壓可有幅值放大。

## 輸出不同，峰值不同

電容電壓傳遞函數的峰值，若 $\zeta<1/\sqrt2$，出現在 $\omega_r=\omega_0\sqrt{1-2\zeta^2}$，不是恰好自然頻率。更大阻尼可能沒有電壓共振峰。不要把電流共振、阻尼自然頻率與電容峰值頻率叫成同一個數字。

## 實體限制

寄生電阻、頻率相依損耗和來源阻抗會改變品質因數。高品質因數代表較尖銳頻率選擇，也常伴隨較長暫態；不能只追求曲線尖而忽略元件耐壓和頻率漂移。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/39.svg" target="_blank" rel="noopener" aria-label="放大串聯RLC共振、品質因數與帶寬圖解"><img src="assets/figures/39.svg" alt="以電阻電壓或串聯電流觀察帶通，共振時電感與電容阻抗抵銷。" loading="lazy"></a><figcaption>串聯 RLC 的共振與頻寬。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「串聯RLC共振、品質因數與帶寬」讀圖：比較相同共振頻率下Q改變的峰形與半功率帶寬。接著回答：固定串聯RLC的電流共振與電容電壓共振，為何可能不在同頻？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**固定串聯RLC的電流共振與電容電壓共振，為何可能不在同頻？

<details><summary>展開解析</summary>

電流由總阻抗最小決定，電容電壓還乘上隨頻率改變的電容阻抗；不同輸出有不同分子和峰值條件。

</details>

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits-with-ac)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
