# BJT指數傳輸、跨導與溫度

$V_{BE}$不是永遠零點七伏特，工作電流決定局部跨導。

## 主動區簡化傳輸

忽略Early、高注入與其他寄生，在指定溫度和主動區內，

$$I_C\approx I_Se^{V_{BE}/V_T},\qquad g_m=\left.\frac{\partial I_C}{\partial V_{BE}}\right|_Q\approx\frac{I_C}{V_T}.$$

飽和電流是模型參數，不等於一般使用時的集極電流；主動區指數式也不能延伸到任意正向基集偏壓。

## 數值例子

集極一毫安、三百克耳文，跨導約三十八點六八毫西門子。小變動一毫伏，線性預測集極電流變約三十八點六八微安；擾動更大時高階項會造成失真。

## 固定電壓與固定電流的差別

溫度改變會同時影響熱電壓與飽和電流；固定$V_{BE}$可能造成電流明顯改變，固定電流則會看到$V_{BE}$漂移。常見溫度補償不能只依一個典型斜率，還需看器件匹配、熱耦合和工作範圍。

## 與β的關係

跨導主要由集極電流決定；$\beta$決定基極電流與輸入動態電阻。把「$\beta$較大」直接等同「任意放大器電壓增益更大」會漏掉偏壓、退化與負載，後面會逐一推導。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/11.svg" target="_blank" rel="noopener" aria-label="放大BJT指數傳輸、跨導與溫度圖解"><img src="assets/figures/11.svg" alt="教學NPN輸出族曲線，低VCE飽和、足夠VCE進入主動區，Early效應造成斜率。" loading="lazy"></a><figcaption>BJT區域要看兩個接面。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「BJT指數傳輸、跨導與溫度」讀圖：用接面偏壓解釋為何開關導通飽和時不能繼續套固定β。再按本節條件回答：一毫安、三百克耳文的BJT跨導約多少？和β是同一個量嗎？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**一毫安、三百克耳文的BJT跨導約多少？和$\beta$是同一個量嗎？

<details><summary>展開解析</summary>

約38.68毫西門子；$\beta$是無因次電流比，跨導是電流對電壓的局部斜率，單位不同。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab06.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab06.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
