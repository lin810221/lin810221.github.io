# 阻抗與導納：電阻、電感、電容

用複數元件關係把同頻微分問題化成代數問題。

## 由元件式推阻抗

使用本課正指數慣例，對角頻率 $\omega>0$：

$$Z_R=R,\qquad Z_L=j\omega L,\qquad Z_C=\frac1{j\omega C}=-\frac j{\omega C},\qquad Y=\frac1Z.$$

阻抗單位歐姆，導納單位西門子。電感正虛部、電容負虛部，與電壓電流超前落後的方向一致。

## 一千赫茲例子

十毫亨電感阻抗約 $j62.832\,\Omega$；一微法電容約 $-j159.155\,\Omega$。同一元件在不同頻率的阻抗不同，不能把這些數字當DC電阻。

## 串並聯仍是代數

同頻串聯阻抗相加，並聯導納相加。要先做複數運算，再取大小和相角，不能把阻抗大小先相加。感容串聯可互相抵消虛部，而正電阻不會以相同方式抵消耗能。

## DC極限與模型

頻率趨近零時，理想電感阻抗趨零、電容阻抗趨無限大；這描述穩態極限，不包含非零初始狀態。電容在切換瞬間可能有有限電壓，電感可能有非零電流，仍需暫態分析處理。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大阻抗與導納：電阻、電感、電容圖解"><img src="assets/figures/32.svg" alt="Z=3+j4Ω，10Vrms電壓為零度，電流2Arms落後53.13度。" loading="lazy"></a><figcaption>複數阻抗與相量方向。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「阻抗與導納：電阻、電感、電容」讀圖：分辨正頻率慣例、阻抗相角與電流落後方向。接著回答：一千赫茲時一微法電容的阻抗是正虛部還是負虛部？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**一千赫茲時一微法電容的阻抗是正虛部還是負虛部？

<details><summary>展開解析</summary>

採正指數慣例，約 $-j159.155\,\Omega$，為負虛部，電流超前電壓。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab18.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab18.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/15-2-simple-ac-circuits)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
