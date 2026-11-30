# hybrid-π與T模型：由Q點導出增量元件

先定偏壓，再把跨導、基極電阻與輸出電阻放回正確端口。

## 模型參數

正向主動區低頻小訊號，

$$g_m\approx\frac{I_C}{V_T},\qquad r_\pi=\frac\beta{g_m},\qquad r_e\approx\frac{V_T}{I_E}.$$

hybrid-π把輸入電阻放在基射之間、跨導源由集極指向射極；T模型方便處理射極電流與退化。兩者是相同線性行為的不同表示，不能把兩組受控關係重複加入。

## 算例

一毫安、$\beta$一百、三百克耳文，跨導約三十八點六八毫西門子、基射動態電阻約二點五八五千歐姆。工作電流加倍，跨導近加倍、動態電阻近減半，但偏壓、耗能與輸入負載也會改變。

## 來源設零

理想DC電壓源在增量模型短路，理想DC電流源開路；這是擾動量為零，不是原本供電和Q點不存在。射極電阻、偏壓電阻仍在，電容是否近開短路需看頻率而不是看它是否畫成「耦合」字樣。

## ro與高頻項

Early效應可用集射間$r_o$近似，高頻再加接面與擴散電容。不同模型層次應逐一標示，不能把低頻無$r_o$公式當成任何頻率、任意增益的完整器件描述。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/16.svg" target="_blank" rel="noopener" aria-label="放大hybrid-π與T模型：由Q點導出增量元件圖解"><img src="assets/figures/16.svg" alt="基射極間rπ、集射極受控電流gm乘vπ；ro在需要時另加入。" loading="lazy"></a><figcaption>hybrid-π小訊號模型。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「hybrid-π與T模型：由Q點導出增量元件」讀圖：用元件斜率建立gm與rπ，說明ro來自哪個效應。再按本節條件回答：為何不能先把供電設零，再用零電流決定跨導？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**為何不能先把供電設零，再用零電流決定跨導？

<details><summary>展開解析</summary>

必須先解原電路DC工作點，再將來源的增量設零；跨導由原Q點電流決定，不會因小訊號等效的供電短路而消失。

</details>

## 選讀：數值驗算

核心閱讀與練習不需程式。在完整程式包的 `examples` 目錄執行 `python lab08.py`，可先用 `python run_lab.py --list` 看機制名稱。輸出是明列參數的教學模型；涉及真實SPICE的案例須另裝ngspice47並依驗證手冊執行。

<!-- example:lab08.py -->

## 來源與模型界線

[本節對應教材或原廠文件](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/lecture-notes/)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
