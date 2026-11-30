# 正弦波、頻率、相位與RMS

峰值、峰對峰值與有效值有不同定義，先確認波形形狀。

## 正弦表示

本課以餘弦和正角頻率表示：

$$v(t)=V_m\cos(\omega t+\phi),\quad\omega=2\pi f,\quad T=\frac1f.$$

$V_m$ 是非負峰值，$f$ 赫茲，$\phi$ 是相位。相位比較須使用同一頻率與同一時間原點，跨不同頻率的固定相位差不是一般概念。

## RMS定義

週期波形的有效值為

$$V_{\mathrm{rms}}=\sqrt{\frac1T\int_0^T v^2(t)\,dt}.$$

零均值純正弦才有 $V_{\mathrm{rms}}=V_m/\sqrt2$。十伏特RMS的純正弦峰值約十四點一四二伏特、峰對峰約二十八點二八四伏特。非正弦波或有DC偏移，需按定義計算。

## 偏移例子

若波形是三伏特DC加上峰值二伏特的零均值正弦，RMS為 $\sqrt{3^2+2^2/2}=\sqrt{11}\,\mathrm{V}$。把最大值五伏特除以平方根二不是正確答案。

## 模擬幅度的界線

SPICE的暫態 `SIN` 振幅是峰值；AC分析的幅度是形式複數激勵，傳遞比與選擇峰值或RMS無關。本課在相量功率中統一使用RMS數值，不能把某個 `AC 1` 自動當作實體來源的有效值而忽略定義。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/31.svg" target="_blank" rel="noopener" aria-label="放大正弦波、頻率、相位與RMS圖解"><img src="assets/figures/31.svg" alt="10Vrms正弦波峰值約14.14V，RMS是等效電阻平均功率的電壓尺度。" loading="lazy"></a><figcaption>正弦峰值與 RMS 不同。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「正弦波、頻率、相位與RMS」讀圖：由同一波形分別讀峰值、峰對峰值與RMS。接著回答：三伏特DC加二伏特峰值純正弦，有效值是多少？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**三伏特DC加二伏特峰值純正弦，有效值是多少？

<details><summary>展開解析</summary>

$V_{rms}=\sqrt{11}\approx3.31662\,\mathrm{V}$。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab17.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab17.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/15-4-power-in-an-ac-circuit)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
