# 串聯RLC：二階方程怎麼來

以電容電壓作輸出，電感電流提供另一個初始條件。

## 從KVL消去電流

串聯 $R,L,C$ 由電壓源驅動，電流流入電容正端。先寫 $v_s=Ri+L\dot i+v_C$，再用 $i=C\dot v_C$：

$$LC\ddot v_C+RC\dot v_C+v_C=v_s.$$

這個係數屬串聯拓撲與電容輸出；並聯RLC不能直接照搬。需要電容初始電壓和電感初始電流兩個狀態。

## 初始導數

$$v_C(0^+)=V_0,\qquad \dot v_C(0^+)=\frac{I_0}{C}.$$

電感電壓則由KVL得到 $v_L(0^+)=V_s-RI_0-V_0$。不能因為輸入是步階，就把電容導數任意設為步階的無限大。

## 固定算例

電感十毫亨、電容一百微法、電阻四歐姆，一伏特步階且兩狀態零初值。初始電容電壓零、斜率零，初始電流斜率為每秒一百安培。輸出一開始是平滑起步，後面會產生阻尼振盪。

## 量綱檢查

電感電容乘積是秒平方，電阻電容乘積是秒，所以每一項都回到伏特。二階方程可以用解析根、狀態空間或數值積分求解；本課先推根與初值，再讓ngspice作獨立比對。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/28.svg" target="_blank" rel="noopener" aria-label="放大串聯RLC：二階方程怎麼來圖解"><img src="assets/figures/28.svg" alt="4Ω、10mH、100μF串聯，觀察電容電壓；初始電流與電壓都為0。" loading="lazy"></a><figcaption>串聯 RLC 的二階狀態。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「串聯RLC：二階方程怎麼來」讀圖：沿唯一串聯路徑核對元件，不只看元件畫在左右哪邊。接著回答：十毫亨、一百微法串聯，電容零伏特、電感零安培，一伏特步階後電容初始斜率是多少？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**十毫亨、一百微法串聯，電容零伏特、電感零安培，一伏特步階後電容初始斜率是多少？

<details><summary>展開解析</summary>

由 $\dot v_C=I_0/C$ 得零；但電感電流初始斜率為 $1/0.01=100\,\mathrm{A/s}$。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab16.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab16.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/14-6-rlc-series-circuits)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
