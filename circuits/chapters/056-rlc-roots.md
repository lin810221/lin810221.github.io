# 自然頻率、阻尼與特徵根

根的位置決定自然響應，先明確是哪一種RLC拓撲。

## 正規化串聯方程

將電容輸出方程除以 $LC$，定義

$$\omega_0=\frac1{\sqrt{LC}},\quad\alpha=\frac R{2L},\quad\zeta=\frac\alpha{\omega_0},\quad s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}.$$

$\omega_0$ 與 $\alpha$ 的單位為每秒，阻尼比無單位。自然頻率不是所有受迫輸出峰值頻率的同義詞，後面還會區分諧振與截止。

## 三種分類

阻尼比小於一為欠阻尼，有共軛複根；等於一為臨界阻尼，有重根；大於一為過阻尼，有兩個負實根。正電阻使根實部為負，無損電阻零時根在虛軸上，振盪不衰減。

## 一組固定元件

十毫亨、一百微法給 $\omega_0=1000\,\mathrm{rad/s}$。四歐姆時 $\alpha=200\,\mathrm{s^{-1}}$，根約 $-200\pm j979.796\,\mathrm{s^{-1}}$；二十歐姆臨界；四十歐姆根約負二百六十七點九五和負三千七百三十二點零五每秒。

## 拓撲限制

對並聯RLC的電壓自然響應，阻尼參數是 $1/(2RC)$，增加並聯電阻反而減弱阻尼。只背串聯公式很容易得出相反設計結論。先從KCL或KVL重建方程，才決定套哪一組參數。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/30.svg" target="_blank" rel="noopener" aria-label="放大自然頻率、阻尼與特徵根圖解"><img src="assets/figures/30.svg" alt="s平面中欠阻尼為共軛複數，臨界重根，過阻尼為兩個負實根。" loading="lazy"></a><figcaption>極點位置決定自然響應形式。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「自然頻率、阻尼與特徵根」讀圖：將每組極點對應到指數、正弦與重根解。接著回答：十毫亨、一百微法的串聯RLC，臨界電阻是多少？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**十毫亨、一百微法的串聯RLC，臨界電阻是多少？

<details><summary>展開解析</summary>

$R_c=2\sqrt{L/C}=20\,\Omega$。並聯拓撲要重新推導。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab16.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab16.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/14-6-rlc-series-circuits)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
