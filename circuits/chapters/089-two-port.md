# 二埠參數：保留端口電壓與電流

一個電壓增益不足以描述負載效應，二埠用四個變數保留互動。

## 端口方向

兩端口電壓上端為正、兩電流都流入網路。阻抗參數可定為

$$\begin{bmatrix}V_1\\V_2\end{bmatrix}=\begin{bmatrix}z_{11}&z_{12}\\z_{21}&z_{22}\end{bmatrix}\begin{bmatrix}I_1\\I_2\end{bmatrix}.$$

每個z參數單位歐姆；例如第二端口開路時，第一端的電壓電流比給 $z_{11}$。有些理想網路的某種參數表示不存在或退化，不能假設所有矩陣總可逆。

## 導納與混合參數

導納參數將電流寫成電壓函數，若z矩陣可逆則y是其逆；混合參數把一個電壓和一個電流作輸出，矩陣項單位會不同。轉換時先寫原始方程和方向，比背誦不同慣例的表格更可靠。

## 級聯用ABCD

本課鏈矩陣採

$$\begin{bmatrix}V_1\\I_1\end{bmatrix}=\begin{bmatrix}A&B\\C&D\end{bmatrix}\begin{bmatrix}V_2\\-I_2\end{bmatrix}.$$

右側負號使 $-I_2$ 等於流向負載的電流，適合串接。A、D無單位，B是歐姆，C是西門子。別的教材若把第二端電流定向外，就可能不顯示負號，引用時要先對方向。

## 量測與適用範圍

參數依頻率和線性工作點而定，不能把一千赫茲的矩陣當成所有頻率共用常數。高頻實務常用散射參數處理行波與端接，屬未來射頻課程；本課先建立集總二埠與負載計算。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/45.svg" target="_blank" rel="noopener" aria-label="放大二埠參數：保留端口電壓與電流圖解"><img src="assets/figures/45.svg" alt="兩端口電流都流入網路，ABCD使用右側負電流向量，負載電流等於−I2。" loading="lazy"></a><figcaption>二埠模型與負載關係。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「二埠參數：保留端口電壓與電流」讀圖：從負載電流推得輸入阻抗與負載後增益，不只乘開路增益。接著回答：本課ABCD右側為何使用負的第二端電流？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**本課ABCD右側為何使用負的第二端電流？

<details><summary>展開解析</summary>

因兩端電流都定義流入網路，負的第二端電流才是流向外部負載的電流，讓鏈式串接方向一致。

</details>

## 來源與使用界線

[對應基礎教材或官方文件](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_III_-_Networks_%28Steer%29/02%3A_Chapter_2/2.2%3A_Two-Port_Networks)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
