# MOS跨導、輸出電阻與gm除以ID

從局部導數建立小訊號模型，不用DC電壓電流比代替。

## 飽和區導數

長通道強反轉、忽略體效應，含一階通道長度調變時，

$$g_m\approx\beta V_{OV}=\frac{2I_D}{V_{OV}},\qquad r_o\approx\frac1{\lambda I_D}.$$

第一式以忽略調變或作局部近似為前提；若同時保留調變，各導數也要一致。輸出電阻來源於汲極電壓改變電流的局部斜率。

## 算例

電流二點五毫安、過驅零點五伏特，跨導十毫西門子；若$\lambda$每伏特零點零二，輸出電阻量級二十千歐姆。與負載電阻並聯後，電壓增益可能比無限輸出阻抗近似小很多。

## gm／ID觀點

長通道平方律下 $g_m/I_D=2/V_{OV}$，顯示低過驅可提高每單位電流跨導。但實體弱反轉、尺寸、速度、噪聲與擺幅有取捨；不能把強反轉式外推到過驅任意接近零而宣稱無限效率。

## 驗證

可對元件電壓施加極小正負變動，用有限差分和解析導數比對。差分過大離開局部、過小受浮點相消影響；SPICE AC則提供另一條線性化路線。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大MOS跨導、輸出電阻與gm除以ID圖解"><img src="assets/figures/20.svg" alt="長通道平方律的輸出族曲線，區域邊界在VDS等於過驅電壓。" loading="lazy"></a><figcaption>MOS截止、三極區、飽和區。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「MOS跨導、輸出電阻與gm除以ID」讀圖：為三條曲線標過驅電壓，說明BJT與MOS的「飽和」不是同一狀態。再按本節條件回答：二點五毫安、零點五伏特過驅，跨導約多少？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**二點五毫安、零點五伏特過驅，跨導約多少？

<details><summary>展開解析</summary>

$g_m=2I_D/V_{OV}=10\,\mathrm{mS}$，適用於此長通道飽和近似。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab11.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab11.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
