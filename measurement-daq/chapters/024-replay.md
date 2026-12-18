## 先讀這張圖

![感測電壓轉為有號碼，再以獨立校準點轉電阻和溫度。報告顯示品質旗標與不確定度。](assets/figures/project.svg)

**讀圖任務**　為資料流的每一段挑一張可重跑的表，找出哪一步要在先判斷品質、哪一步才應報區間。

## 重跑三種資料情境

例程有基準、校準後漂移、缺筆與超量程三類固定情境。每個專題紀錄窗預排 20 筆，以 10 Hz 合成硬體時間戳。缺筆情境少序號 7，另一筆帶模擬超量程旗標，所以有效 18 筆。程式先讀回原始碼、驗排序和旗標，再用校準係數轉溫度，保存有效數和由穩定樣本推得的摘要。

~~~text
python examples/pt100_report.py --case nominal
python examples/pt100_report.py --case drift
python examples/pt100_report.py --case gaps --csv
python -m unittest discover -s examples -v
~~~

## 別從好看的區間推論硬體通過

此處使用合成獨立分量示範 $k=2$ 的擴展不確定度，校準貢獻取 0.08 攝氏度，安裝貢獻取 0.06 攝氏度。資料瑕疵視為待重測，即使對有效樣本算出的示範平均仍接近參考值。若漂移已令原校準失效，更不能以原模型的區間宣稱實機已知涵蓋程度。真實驗收需要參考標準、準確時基、相關和環境試驗。

## 練習與解析

保留原始 CSV，對照三情境的有效筆數、留出殘差、擴展不確定度及結論。若想加成功率指標，應明列母數是排定時窗內的全部樣本。把版本、資料、模型假設和 10 至 40 攝氏度的驗證證據一起提交，別只留最後一行結果。

[到總覽操作實驗](#overview/labs)　[下載離線運算範例](examples.zip)

### 跨課閱讀

[電子學與類比電路](../analog-electronics/index.html)補運放與前端，[應用統計](../applied-statistics/index.html)補統計估計，[嵌入式系統](../embedded-systems/index.html)補硬體擷取。

## 驗收筆記

先在同一組合成資料重跑名目、漂移和缺筆案例，再對照不確定度假設與有效窗口。若接實物，使用獨立參考重新做端到端的驗證。 把儀器及檔位寫入量測記錄，並分開記錄假設、測到的值與仍需補驗的條件。

## 參考資料

[TI A Basic Guide to RTD Measurements，SBAA275A](https://www.ti.com/lit/an/sbaa275a/sbaa275a.pdf)、[TI ADS111x 資料表](https://www.ti.com/lit/ds/symlink/ads1115.pdf)、[BIPM／JCGM 計量指南及 GUM 修訂](https://www.bipm.org/en/committees/jc/jcgm/publications)。圖解是課程原創簡化示意，資料查核日 2026-12-18。
