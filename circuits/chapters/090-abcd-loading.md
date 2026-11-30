# ABCD級聯與負載後增益

矩陣相乘後仍須加終端條件，開路增益不是最終輸出。

## 基本元件鏈矩陣

串聯阻抗 $Z$ 與並聯導納 $Y$ 的矩陣依序為

$$T_Z=\begin{bmatrix}1&Z\\0&1\end{bmatrix},\qquad T_Y=\begin{bmatrix}1&0\\Y&1\end{bmatrix},\qquad T=T_ZT_Y.$$

順序按從輸入到輸出的實際排列，矩陣乘法一般不交換。串聯後並聯得到 $A=1+ZY,B=Z,C=Y,D=1$。

## 負載條件

終端負載 $Z_L$ 有 $-I_2=V_2/Z_L$，因此

$$\frac{V_2}{V_1}=\frac1{A+B/Z_L},\qquad Z_{in}=\frac{AZ_L+B}{CZ_L+D}.$$

這裡的輸入是網路第一端電壓；若來源還有串聯阻抗，須再加來源分壓，不能把網路端口電壓直接當理想源電壓。

## 數值例子

串一千歐姆、並一毫西門子、負載一千歐姆，矩陣為 $\begin{bmatrix}2&1000\\0.001&1\end{bmatrix}$，負載後電壓比三分之一、輸入阻抗一千五百歐姆。直接在原圖看，兩個一千歐姆並聯成五百，再與前級一千串聯，也得到相同答案。

## 交付檢查

每個頻率獨立求矩陣，核對尺寸、單位、乘法順序和電流負號。對互易的這組串並聯網路，行列式為一，可作代數檢查；有主動受控源時不應無條件假設仍互易。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/45.svg" target="_blank" rel="noopener" aria-label="放大ABCD級聯與負載後增益圖解"><img src="assets/figures/45.svg" alt="兩端口電流都流入網路，ABCD使用右側負電流向量，負載電流等於−I2。" loading="lazy"></a><figcaption>二埠模型與負載關係。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「ABCD級聯與負載後增益」讀圖：從負載電流推得輸入阻抗與負載後增益，不只乘開路增益。接著回答：串一千歐姆、並一毫西門子，再接一千歐姆負載，電壓增益多少？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**串一千歐姆、並一毫西門子，再接一千歐姆負載，電壓增益多少？

<details><summary>展開解析</summary>

負載後增益 $1/3$、輸入阻抗1500歐姆；開路增益 $1/2$ 不能直接當負載答案。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab23.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab23.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_III_-_Networks_%28Steer%29/02%3A_Chapter_2/2.2%3A_Two-Port_Networks)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
