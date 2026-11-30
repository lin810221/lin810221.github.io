# 修正節點分析 MNA：電壓與源電流一起解

在節點未知數外加入電壓源電流，讓所有元件有統一表示。

## 為何加入電流未知數

純節點法遇到浮接電壓源要建超節點。MNA直接新增該源電流，把它放入兩端KCL，再增加源的電壓約束。典型結構是

$$\begin{bmatrix}G&B\\C&D\end{bmatrix}\begin{bmatrix}v\\i_V\end{bmatrix}=\begin{bmatrix}j\\e\end{bmatrix}.$$

$v$ 是非參考節點電位，$i_V$ 是電壓定義支路的電流；$G$ 包含電導，來源與受控關係進入其他區塊。一般含受控源時不能假設矩陣對稱，也不能把各區塊都當同一量綱。

## 一顆電阻的蓋章

正電阻接 $a,b$，電導 $g=1/R$；在兩端的對角項加 $g$，兩個交叉項減 $g$。若一端是參考節點，省略其未知列。電流源從 $a$ 到 $b$ 則右側 $a$ 減來源電流、$b$ 加來源電流。

## 一顆電壓源的蓋章

來源正端 $a$、負端 $b$，新增電流正向 $a$ 到 $b$；$a$ KCL加該電流，$b$ KCL減該電流，新增列 $V_a-V_b=V_s$。本課DC理想電感也以零伏特約束處理；DC電容則開路。

## 小型求解器範圍

`circuit_core.py` 使用複數高斯消去與縮放選主元，支援電阻、獨立源、四種受控源及儲能元件的DC／單頻模型。它沒有瞬態積分、非線性迭代或大型稀疏矩陣最佳化。程式是可檢查的教育核心，完整SPICE仍由ngspice負責。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener" aria-label="放大修正節點分析 MNA：電壓與源電流一起解圖解"><img src="assets/figures/12.svg" alt="電阻KCL方程加上電壓源約束形成區塊矩陣，未知數包含源支路電流。" loading="lazy"></a><figcaption>MNA 同時求節點電壓與源電流。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「修正節點分析 MNA：電壓與源電流一起解」讀圖：用KCL和源約束分別核對每一列方程的單位。接著回答：MNA新增電壓源電流後，為什麼還必須新增一條電壓方程？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**MNA新增電壓源電流後，為什麼還必須新增一條電壓方程？

<details><summary>展開解析</summary>

新增未知數需要來源關係約束；KCL只能描述流量，無法自行強制兩端電壓差等於來源設定。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab05.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab05.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/lecture-notes/)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
