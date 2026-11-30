# Miller效應與高頻輸入負載

跨輸入輸出的寄生電容會因反相增益形成更大的輸入等效。

## 從電容電流推等效

跨接電容 $C_f$ 的兩端電壓為 $v_i$ 和 $v_o=Av_i$，若該頻帶的增益可近似常數，輸入電流為 $sC_f(v_i-v_o)$，因此

$$C_{in,M}\approx C_f(1-A).$$

反相增益負二十、跨接電容八皮法，輸入Miller等效約一百六十八皮法。這不是憑空增加能量，而是從端口電流看出的等效。

## 與來源電阻形成極點

來源與偏壓看入電阻和總輸入電容形成高頻限制。放大增益提高可能同時加重Miller效應，讓可用頻寬降低。不能只根據器件轉換頻率就推完整放大器頻寬。

## 近似條件

當增益本身已隨頻率明顯變動、輸出負載強互動、或多個高頻極點接近時，用固定Miller電容會失準。應回完整小訊號模型，保留跨接電容與兩端節點一起解。

## 架構取捨

共基極、共閘極或疊接可降低某些電壓擺動，減少Miller負擔，但需要額外偏壓、元件和電壓餘裕。改善頻寬也要查雜訊、輸入阻抗與穩定性，不能只追一個高頻數字。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/26.svg" target="_blank" rel="noopener" aria-label="放大Miller效應與高頻輸入負載圖解"><img src="assets/figures/26.svg" alt="反相增益A的兩端跨電容Cf，輸入等效約Cf乘一減A。" loading="lazy"></a><figcaption>Miller效應：跨輸入輸出的電容會被增益放大。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「Miller效應與高頻輸入負載」讀圖：利用電容電流依兩端電壓差，解釋反相增益造成輸入電容放大。再按本節條件回答：八皮法跨接在增益負二十的輸入輸出間，輸入Miller近似是多少？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**八皮法跨接在增益負二十的輸入輸出間，輸入Miller近似是多少？

<details><summary>展開解析</summary>

$C_f(1-A)=8\times21=168\,\mathrm{pF}$，前提是該頻帶增益近似常數。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab13.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab13.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
