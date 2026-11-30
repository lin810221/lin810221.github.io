# 主動低通與Sallen-Key：Q與增益的關係

先推指定拓撲，再選濾波規格，不把兩顆RC隨便相乘。

## 等值理想拓撲

兩個相同電阻R、相同電容C，電壓控制源非反相增益K，指定Sallen-Key連接可得

$$H(s)=\frac{K}{1+(3-K)sRC+(sRC)^2},\quad\omega_0=\frac1{RC},\quad Q=\frac1{3-K}.$$

等值元件時需 $K<3$ 才有正阻尼。這個係數依圖中回授電容位置，不能套到任意二階RC網路。

## Butterworth例子

取 $Q=1/\sqrt2$，需 $K=3-\sqrt2\approx1.585786$。電阻十千歐姆、電容十奈法，自然頻率約一千五百九十一點五五赫茲；在此特定Butterworth情況，幅值比DC增益低約三點零一分貝。

## 實體運放的影響

理想K不隨頻率變，實體運放則有有限增益、頻寬、輸出阻抗和負載。高Q對元件比值與增益誤差更敏感，需查容差與相位，不是只用名目K就完成。

## 選濾波器要有規格

寫通帶、阻帶、衰減、相位、負載、信號大小與允許誤差，再決定階數和架構。本課固定SPICE只驗證理想VCVS等值拓撲，沒有把它冒稱真實運放完整濾波性能。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/37.svg" target="_blank" rel="noopener" aria-label="放大主動低通與Sallen-Key：Q與增益的關係圖解"><img src="assets/figures/37.svg" alt="兩串R、輸入中點到輸出的C、第二節點到0的C，理想VCVS增益K。" loading="lazy"></a><figcaption>等值Sallen-Key低通：Q由回授增益決定。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「主動低通與Sallen-Key：Q與增益的關係」讀圖：追第一節點KCL的回授電容項，說明為何不能只當兩段無緩衝RC。再按本節條件回答：等值Sallen-Key要Butterworth的Q，理想增益K應是多少？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**等值Sallen-Key要Butterworth的Q，理想增益K應是多少？

<details><summary>展開解析</summary>

$K=3-\sqrt2\approx1.585786$，並維持圖示拓撲和理想增益假設。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab20.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab20.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
