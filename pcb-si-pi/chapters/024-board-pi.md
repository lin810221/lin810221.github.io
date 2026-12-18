## 先讀這張圖

![訊號由驅動經走線到接收端。電源經路徑與去耦供負載，分別核對反射和負載端阻抗。](assets/figures/project.svg)

**讀圖任務**　從負載端往回找串聯電源路徑、大電容、本地電容和阻尼支路，標明它們在模型的接點。

## 重跑頻率掃描

暫態預算 50 mV、合成負載階躍 0.5 A，目標取 100 mΩ。模型用串聯電阻和電感作為電源到負載的路徑，以並聯串聯 RLC 支路表示各顆電容。三案比較只有大電容、加入本地低 ESR 電容及再加阻尼支路。曲線從 10 kHz 至 100 MHz，不代表整段都是實際規格要求。另看指定的 100 kHz 至 20 MHz 教學頻帶。

| 模型支路 | 電容 | 串聯電阻 | 串聯電感 |
| --- | --- | --- | --- |
| 電源至負載路徑 | — | 25 mΩ | 30 nH |
| 大容量電容 | 22 µF | 25 mΩ | 3 nH |
| 本地去耦 | 100 nF | 12 mΩ | 0.6 nH |
| 示範阻尼 | 1 µF | 100 mΩ | 0.8 nH |

~~~text
python examples/board_report.py
python examples/board_report.py --pdn-csv
python -m unittest discover -s examples -v
~~~

## 將模型結論整理成驗收表

保存每組的目標、最大掃描值及出現頻率，另標示高頻共有寄生、穩壓器閉迴路與負載源在這份模型中的缺口。把第一輪候選交給更貼近實物的模型和量測，再決定版圖是否可放行。若新加電容令反共振更高，回頭查相鄰支路和阻尼，避免只看總電容量。

## 練習與解析

從計算報表找一個頻點，解釋加入本地電容與加入具 ESR 的阻尼電容如何造成不同行為。對同一塊板另列 TDR、眼圖、負載步階和 PDN 阻抗的待驗欄位。只有原始條件和證據一起保存，數值才帶得回下一個板版號。

[到總覽操作實驗](#overview/labs)　[下載離線程式](examples.zip)

搭配[訊號與系統](../signals-systems/index.html)複習頻域，[電力電子與電源設計](../power-electronics/index.html)補穩壓器與迴路，[電子量測](../measurement-daq/index.html)補探棒與校準。

## 驗收筆記

為負載位置各留一項頻域與時域證據。若阻抗掃描達到教學目標，實板仍需檢查負載電流波形、穩壓器、板間公差與量測治具。輸出的 CSV 附上程式版本及元件參數。

## 參考資料

[TI 高速介面佈局指南 SPRAAR7J](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf)、[Altera AN 574 電源配送網路設計](https://docs.altera.com/api/khub/documents/LWw5Chr_O7xS3YX0F2Et3A/content)、[Keysight TDR／TDT 原理](https://helpfiles.keysight.com/scopes/FlexDCA-UG/Content/Topics/TDR-TDT-Mode/Reference/b_tdr_concepts.htm)。圖解是課程原創簡化示意，資料查核日 2026-12-18。
