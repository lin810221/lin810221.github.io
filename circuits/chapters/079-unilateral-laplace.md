# 單邊拉氏轉換：把初始狀態帶入代數

相量只處理穩態，拉氏域可同時描述切換與自然響應。

## 轉換定義

對適當增長條件的因果時間函數，單邊轉換概念為

$$X(s)=\int_{0^-}^{\infty}x(t)e^{-st}\,dt,\qquad s=\sigma+j\omega.$$

以切換前極限保留初值，實部控制收斂。把 $s$ 當普通頻率會漏掉自然衰減和初始條件；虛軸頻率響應只是特定穩定條件下的切片。

## 常用對照

$$1\longleftrightarrow\frac1s,\qquad e^{-at}\longleftrightarrow\frac1{s+a},\qquad\dot x\longleftrightarrow sX(s)-x(0^-).$$

前兩式對因果函數，收斂區域需位於相應極點右側。導數式的初值項正是記錄原來能量的關鍵，不能在非零初值問題直接刪掉。

## 一階例子

若 $\tau\dot v+v=V_s$、初始 $V_0$，變換後有 $(1+s\tau)V(s)=V_s/s+\tau V_0$。右側一項來自外部步階，另一項來自初始狀態，這與零狀態／零輸入分解一致。

## 使用順序

先在時域明確寫狀態、初值和來源，再變換成代數，解出需要的輸出，最後部分分式反變換並查初終值。不是把所有微分符號機械換成 $s$ 就完成，漏初值會得到另一個問題。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大單邊拉氏轉換：把初始狀態帶入代數圖解"><img src="assets/figures/40.svg" alt="單邊拉氏轉換中，電容與電感的初值會成為等效源，不能只換阻抗。" loading="lazy"></a><figcaption>拉氏模型必須保留初始狀態。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「單邊拉氏轉換：把初始狀態帶入代數」讀圖：指出初始電容電壓和電感電流分別進入哪個方程。接著回答：單邊拉氏轉換中，導數為何不能只換成s乘轉換量？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**單邊拉氏轉換中，導數為何不能只換成s乘轉換量？

<details><summary>展開解析</summary>

還有負初值項 $-x(0^-)$，它保留切換前狀態；只換成乘s相當於假設初始狀態為零。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab21.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab21.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/pages/lecture-notes/)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
