# Early效應與輸出電阻

主動區輸出曲線仍有斜率，電晶體不是完美電流源。

## 一階Early近似

在適當主動區內，常用

$$I_C\approx I_Se^{V_{BE}/V_T}\left(1+\frac{V_{CE}}{V_A}\right),\qquad r_o\approx\frac{V_A}{I_C}.$$

這是簡化趨勢式，完整SPICE的基區寬度調變可能以不同內部關係實作；不能要求每個模型逐位等於此近似。輸出電阻是工作點局部導數倒數。

## 增益的影響

一毫安、Early電壓一百伏特，輸出電阻約一百千歐姆。若集極電阻三點三千歐姆、負載十千歐姆，實際交流負載還要和輸出電阻並聯；若主動負載本來很高阻，忽略它可能帶來更明顯增益誤差。

## 電流源的影響

電流鏡輸出電壓與參考顆不同時，Early效應會改變兩側電流，單純匹配基射電壓不足以保證相同電流。疊接等架構可提高輸出阻抗，但需要更多電壓餘裕，不能只追求高阻而忘記順從範圍。

## 模型比較

固定QN案例刻意略Early，以便和解析式直接核對；AnalogBench的QP另加Early與接面電容。兩者結果有差別是預期模型差異，不應為了數字一致就把較完整模型的參數關掉而不說明。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/11.svg" target="_blank" rel="noopener" aria-label="放大Early效應與輸出電阻圖解"><img src="assets/figures/11.svg" alt="教學NPN輸出族曲線，低VCE飽和、足夠VCE進入主動區，Early效應造成斜率。" loading="lazy"></a><figcaption>BJT區域要看兩個接面。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「Early效應與輸出電阻」讀圖：用接面偏壓解釋為何開關導通飽和時不能繼續套固定β。再按本節條件回答：一毫安、Early電壓一百伏特，輸出電阻量級是多少？是否等於實體串了一顆電阻？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**一毫安、Early電壓一百伏特，輸出電阻量級是多少？是否等於實體串了一顆電阻？

<details><summary>展開解析</summary>

約100千歐姆，是局部輸出斜率的等效，不是實體額外串阻；增益中通常和集極負載並聯。

</details>

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
