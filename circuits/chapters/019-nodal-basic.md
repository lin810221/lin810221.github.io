# 節點電壓法：把KCL寫成系統

未知量選非參考節點電位，電阻電流用端點差表示。

## 列式的固定步驟

先合併理想導線、選參考節點、標所有非參考電位。每個未知節點以流出為正，把電阻電流寫成端點電位差除以電阻，再加入來源注入。對節點 $a$：

$$\sum_{k\in\mathcal N(a)}\frac{V_a-V_k}{R_{ak}}=I_{a,\mathrm{inj}}.$$

右側是淨注入電流；抽走電流取負。節點與已知電壓源正端直接相連時可先代已知值。

## 兩未知節點算例

十二伏特經一千歐姆到 $a$；$a$ 經兩千歐姆到0、經一千歐姆到 $b$；$b$ 經三千歐姆到0。以毫西門子和毫安列式：

$$\begin{bmatrix}2.5&-1\\-1&4/3\end{bmatrix}\begin{bmatrix}V_a\\V_b\end{bmatrix}=\begin{bmatrix}12\\0\end{bmatrix}.$$

解得 $V_a=48/7\,\mathrm{V}$、$V_b=36/7\,\mathrm{V}$。回算兩節點間電流為 $12/7\,\mathrm{mA}$，上臂電流為 $36/7\,\mathrm{mA}$。

## 矩陣的結構

純電阻網路的對角項是接到該節點的電導總和，非對角項是兩節點間電導的負值。加一條真正接地支路會增加對角項；受控源則可能破壞對稱性，不能把純被動網路的結構無條件套用。

## 回算而非只交電位

題目若要求支路電流或功率，求節點只是中途。要按原來箭頭回算，再核對KCL、KVL和功率。選不同參考點不改變支路壓差；程式中的節點字串也只是標記，不代表幾何位置。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/10.svg" target="_blank" rel="noopener" aria-label="放大節點電壓法：把KCL寫成系統圖解"><img src="assets/figures/10.svg" alt="a與b之間2V電壓源，兩端各1k接0，1mA注入a。" loading="lazy"></a><figcaption>超節點：浮接電壓源的約束。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「節點電壓法：把KCL寫成系統」讀圖：辨識超節點的外部支路與內部電壓約束。接著回答：上述網路中a、b電位各是多少，a到b電流是多少？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**上述網路中a、b電位各是多少，a到b電流是多少？

<details><summary>展開解析</summary>

$V_a=48/7\approx6.857\,\mathrm{V}$，$V_b=36/7\approx5.143\,\mathrm{V}$，$I_{ab}=12/7\approx1.714\,\mathrm{mA}$。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab06.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab06.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/10-3-kirchhoffs-rules)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
