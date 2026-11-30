# 資料字典與模型契約

|檔案／量|定義|
|---|---|
|`analog_core.py`|SI、有限參數與區域檢查；二極體指數、BJT主動、長通道MOS、線性回授與噪聲模型|
|`thermal_voltage`|絕對溫度K，回傳伏特；不能只改此量模擬真實器件全溫漂|
|`bjt_bias`|固定β、無Early與高注入的主動區根；若集極不高於基極，拒絕沿用此模型|
|`ce_gain`|基極增益、來源增益與看入阻抗分開，阻抗可為複數，略ro與高頻寄生|
|`mos_current`|β含W/L，飽和式有一半；VDS非負，無體效應；可選一階λ|
|`diff_pair`|尾源是射極總電流，集極總和乘β除以β加一|
|`noise`|不相關白雜訊與磚牆等效帶寬；RMS不等於峰值|
|`harmonics`|均勻相干樣本、先去DC、指定諧波；THD不含完整THD+N|
|`teaching.lib`|DT/DZ/QN/MN等原創教學參數，300K；不是廠商保證器件|
|`netlists/cases.json`|19個固定案例的觀測名稱、機制與模型條件|
|`verification/spice-results.json`|實際ngspice47結果；解析誤差逐輸出帶單位，範圍驗收另標示|
|`verification/analogbench-summary.json`|作者實際QP模擬摘要，沒有作者絕對路徑|
|`ac.csv`|Hz、增益實部／虛部，來源AC1；相量比和峰值／RMS選擇無關|
|`small-transient.csv`|秒、輸出伏特；來源5毫伏峰值，儲存40到60毫秒|
|`large-transient.csv`|秒、輸出伏特；來源200毫伏峰值，非線性暫態|
|`noise.csv`|Hz、輸出伏特每平方根赫茲；功率積分需先平方密度|
|`summary.transient`|56到60毫秒四整週期，4096均勻插值點；二到八次諧波與基波比|
|`summary.noise`|1Hz到10MHz上密度平方的梯形積分，有限頻帶模型值|
|`manifest.json`|報告位元組SHA256，證明完整性，不證明物理正確|

本課手算AC採RMS與正時間指數，SPICE暫態SIN幅值為峰值。圖解與互動中使用簡化模型時會註明；專題互動切換兩份真實模擬摘錄，沒有把未執行振幅插造為新實驗。所有量測相關結果均為軟體，未作實體測量。
