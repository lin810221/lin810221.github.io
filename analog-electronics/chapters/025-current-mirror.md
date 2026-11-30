# BJT電流鏡：參考、基極電流與順從範圍

匹配器件共用$V_{BE}$，但輸出還受基極電流與端口電壓限制。

## 理想匹配起點

左顆集極接基極、右顆共用基極，兩顆射極同參考。忽略Early且器件匹配時，兩顆相同$V_{BE}$對應近似相同集極電流。但參考來源除了供左集極，還要供兩顆基極。

## 有限β推導

相同尺寸與$\beta$時，參考節點KCL給

$$I_{ref}=I_C+2\frac{I_C}{\beta},\qquad I_{out}=\frac{I_{ref}}{1+2/\beta}.$$

一毫安參考、$\beta$一百，輸出約零點九八零三九毫安。若右顆面積為左顆的 $m$ 倍，簡化模型變為 $mI_{ref}/[1+(1+m)/\beta]$，仍需匹配與主動區。

## 順從與輸出電阻

輸出端太低可能使右顆進入飽和，電流關係失效；輸出電壓不同又會因Early而改變電流。疊接或改良鏡能降低部分誤差，但增加元件與電壓餘裕需求，不是沒有代價的精密來源。

## SPICE比對

固定QN案例輸出端三伏特、參考一毫安，刻意不含Early，讓有限$\beta$公式能直接驗收。接到真實負載後仍要重新查輸出範圍、雜訊、啟動和溫漂。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/15.svg" target="_blank" rel="noopener" aria-label="放大BJT電流鏡：參考、基極電流與順從範圍圖解"><img src="assets/figures/15.svg" alt="兩顆匹配NPN共用基極，左顆集極與基極相連；參考電流分給兩基極。" loading="lazy"></a><figcaption>簡單BJT電流鏡也有基極電流誤差。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「BJT電流鏡：參考、基極電流與順從範圍」讀圖：追蹤參考節點KCL，指出為何輸出不精確等於參考電流。再按本節條件回答：一毫安參考、β一百的簡單匹配電流鏡，輸出是否正好一毫安？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**一毫安參考、$\beta$一百的簡單匹配電流鏡，輸出是否正好一毫安？

<details><summary>展開解析</summary>

約 $1/1.02=0.980392\,\mathrm{mA}$，差來自兩顆基極電流；尚未計Early與失配。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab16.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab16.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
