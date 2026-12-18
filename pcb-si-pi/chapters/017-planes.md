## 先讀這張圖

![穩壓器、板上平面、封裝與晶粒形成多節路徑。共同回流會讓同步切換影響其他網路。](assets/figures/integration.svg)

**讀圖任務**　沿供電階層由穩壓器、板上平面到封裝與晶粒，指出負載側看見的每段串聯路徑。

## 多層供電是一個多節網路

低頻通常受穩壓器的閉迴路、負載電流及大電容主導。中頻有平面擴散、過孔、元件連線與去耦。更高頻可能由封裝、晶粒和空間模態主導。不能把任何頻段用一條常數阻抗代表，也不能將穩壓器當成全頻理想電壓源。各段模型和實測的可用頻帶要一起交接。

## 平面對電容的近似

對遠小於相關波長、重疊面積 $A$、介電距離 $d>0$ 的理想平行平面，忽略邊緣、空洞與分布效應時，用絕對介電常數 $\epsilon$ 初估電容。

$$
C_{\rm plane}\approx\frac{\epsilon A}{d}
$$

取相對介電常數 4、5 cm 乘 5 cm、100 µm 間距，約 0.885 nF。此估算顯示靠近的平面能提高耦合，實際 impedance 還受平面形狀、擴散和介面如連接器影響。電源分區也不能把信號的相鄰高頻參考意外切開。

## 練習與解析

某個大面積電源島的直流壓降很小，快速位元切換時負載仍重啟。先看封裝、過孔和本地回流。量大電容端與器件腳側可分辨供應端雜訊和板上瓶頸，避免只在穩壓器端量到平坦就宣稱負載穩定。

## 驗收筆記

若以平面作高頻電流通路，保存電源與接地重疊範圍、間距、切槽和連接器位置。場模型應列出注入點及觀察點，讓不同位置的阻抗結果能直接對回板圖。

## 參考資料

[Altera AN 574 電源配送網路設計](https://docs.altera.com/api/khub/documents/LWw5Chr_O7xS3YX0F2Et3A/content)、[Analog Devices MT-101 去耦技術](https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf)、[Analog Devices 混合訊號 PCB 與接地](https://www.analog.com/en/resources/analog-dialogue/articles/2022/09/02/02/40/what-are-the-basic-guidelines-for-layout-design-of-mixed-signal-pcbs.html)。圖解是課程原創簡化示意，資料查核日 2026-12-18。
