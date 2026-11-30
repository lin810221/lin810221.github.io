# 長通道平方律：先判工作區再代式

$\beta$包含製程跨導參數和尺寸比例，本課明定不再額外重複乘一次。

## 三個區域

令過驅電壓 $V_{OV}=V_{GS}-V_{th}$，$\beta=\mu_nC_{ox}W/L>0$。NMOS取非負$V_{DS}$，忽略體效應與通道長度調變：

$$I_D=\begin{cases}0,&V_{OV}\le0,\\\beta(V_{OV}V_{DS}-V_{DS}^2/2),&0\le V_{DS}<V_{OV},\\\beta V_{OV}^2/2,&V_{DS}\ge V_{OV}>0.\end{cases}$$

這個$\beta$定義在飽和式前仍有一半；其他教材可能把一半包進參數，引用前必須對定義。

## 數值例子

$\beta$零點零二安培每伏特平方、閾值一伏特、$V_{GS}$一點五伏特。$V_{DS}$三伏特屬飽和，電流二點五毫安；$V_{DS}$零點一伏特屬三極區，電流零點九毫安。兩者$V_{GS}$相同，輸出區域不同。

## 飽和的語意

MOS飽和是通道夾止相關的放大區域，和BJT飽和的兩接面正偏不同。作低阻導通開關通常希望$V_{DS}$小、工作在三極區；不要只因「飽和」聽起來像充分導通就選錯式。

## 現代器件限制

速度飽和、次臨界、遷移率退化、DIBL和短通道效應會使平方律失準。板級離散MOS也不宜靠任意假設 $W/L$取代原廠模型。本課公式是明確邊界的教學起點。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大長通道平方律：先判工作區再代式圖解"><img src="assets/figures/20.svg" alt="長通道平方律的輸出族曲線，區域邊界在VDS等於過驅電壓。" loading="lazy"></a><figcaption>MOS截止、三極區、飽和區。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「長通道平方律：先判工作區再代式」讀圖：為三條曲線標過驅電壓，說明BJT與MOS的「飽和」不是同一狀態。再按本節條件回答：同一VGS一點五伏特、閾值一伏特，VDS零點一與三伏特分別什麼區域？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**同一$V_{GS}$一點五伏特、閾值一伏特，$V_{DS}$零點一與三伏特分別什麼區域？

<details><summary>展開解析</summary>

過驅0.5伏特，前者三極區、後者飽和；指定$\beta$0.02時電流分別0.9與2.5毫安。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab11.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab11.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
