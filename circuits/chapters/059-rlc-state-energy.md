# RLC初始能量與無阻尼極限

非零初值改變自然響應，無電阻不會自動收斂到DC答案。

## 狀態形式

對串聯RLC選電容電壓和電感電流：

$$\dot v_C=\frac{i_L}C,\qquad\dot i_L=\frac{v_s-Ri_L-v_C}L.$$

初始兩個量能完整設定未來。只給電容電壓，不給電感電流，通常不足以決定二階響應。

## 無來源能量

兩儲能之和與導數為

$$W=\frac12Cv_C^2+\frac12Li_L^2,\qquad\dot W=-Ri_L^2.$$

當電阻正，總儲能不增；當電阻零，總儲能守恆，能量在電場與磁場間交換。狀態會振盪，不一定存在終值。

## 無損步階例子

電阻零、零初值、一伏特步階，電容電壓為 $1-\cos\omega_0t$，在零與二伏特間持續振盪。把電容DC開路、電感DC短路得到一伏特，只是一個平衡點，不是這個無阻尼初值問題的長時間極限。

## 模型與現實

實體線路通常有損耗，因此理想無損振盪是用來理解極限的模型。若模擬中無損系統振幅慢慢變化，也可能是數值積分能量誤差；須縮步長、改演算法與解析解交叉檢查，不應立刻解讀成真實阻尼。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/28.svg" target="_blank" rel="noopener" aria-label="放大RLC初始能量與無阻尼極限圖解"><img src="assets/figures/28.svg" alt="4Ω、10mH、100μF串聯，觀察電容電壓；初始電流與電壓都為0。" loading="lazy"></a><figcaption>串聯 RLC 的二階狀態。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「RLC初始能量與無阻尼極限」讀圖：沿唯一串聯路徑核對元件，不只看元件畫在左右哪邊。接著回答：理想無損LC零初值接一伏特步階，為何不能說最後就是一伏特？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**理想無損LC零初值接一伏特步階，為何不能說最後就是一伏特？

<details><summary>展開解析</summary>

輸出 $1-\cos\omega_0t$ 持續振盪，沒有長時間極限；一伏特是平衡點，並非此初值響應的終值。

</details>

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/14-5-oscillations-in-an-lc-circuit)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
