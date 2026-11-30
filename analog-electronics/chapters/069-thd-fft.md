# THD、THD+N與FFT：相干取樣先成立

頻譜的每根柱子都有定義，不能把洩漏或雜訊全叫作諧波。

## 諧波失真

以同種RMS幅值，指定諧波集合的THD為

$$\mathrm{THD}=\frac{\sqrt{\sum_{k=2}^{K}V_{k,rms}^2}}{V_{1,rms}}.$$

二次諧波為基波十分之一、其他為零，THD為百分之十。峰值比也可使用，但所有項必須一致；分母不可為零。

## THD+N不同

THD+N通常在明列頻帶排除基波後，看剩餘雜訊與失真，依儀器和規範定義實作。它不能只把前幾根諧波平方和就稱完成。DC是否移除、帶寬、窗口和校正都要記錄。

## 相干與洩漏

矩形窗下若訊號在觀測區不是整數週期，基波能量會洩到其他頻點，可能被誤認失真。加窗會改幅度校正與雜訊帶寬，也不是隨便換窗就得到真實THD。

## 本課方法

核心實驗用均勻相干樣本驗證已知諧波；專題將SPICE自適應時間點插值成四個完整週期、四千零九十六點，計二到八次諧波。記錄插值與有限諧波範圍，不宣稱THD+N或精密儀器結果。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/41.svg" target="_blank" rel="noopener" aria-label="放大THD、THD+N與FFT：相干取樣先成立圖解"><img src="assets/figures/41.svg" alt="原創相干取樣算例，基波峰值一、二次零點一、三次零點零二、四次零點零零五。" loading="lazy"></a><figcaption>THD的分子是諧波，不包含所有雜訊。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「THD、THD+N與FFT：相干取樣先成立」讀圖：由柱高求諧波比，說明FFT取樣不相干時洩漏會如何誤導。再按本節條件回答：基波峰值一、二次零點一、其餘零，同樣慣例下THD多少？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**基波峰值一、二次零點一、其餘零，同樣慣例下THD多少？

<details><summary>展開解析</summary>

0.1，即10%；若還有雜訊與帶外成分，需另依THD+N定義處理。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab22.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab22.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
