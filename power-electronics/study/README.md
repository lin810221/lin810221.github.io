# 電力電子與電源設計學習包

先閱讀課內單元，再用 `assets/figures/` 的 12 張示意圖和[設計驗收表](acceptance.md)記錄自己的推導、計算及量測待辦。

1. 畫出各拓樸的導通、續流路徑，統一電感電流與電容電流的參考方向。
2. 依理想 CCM 假設計算占空、峰谷與週期漣波，再依谷流辨認何時需要換模型。
3. 比較有效電容與負載階躍下陷，將損耗、功耗和熱分開列成預算。
4. 重跑 36 組低壓 Buck 角落，將待實板量測的欄位保留為待驗。

## 來源與適用範圍

官方資料查核日為 2026-12-17。Buck 算例以 TI SLVA477C（2026 年 9 月修訂）核對，Boost 與四開關拓樸分別參考 SLVA372D 和 SLVA535B。迴路補償參考 SLVA662，熱模型參考 SPRA953D，佈局參考 Analog Devices AN-1119。

- [TI 降壓功率級](https://www.ti.com/lit/an/slva477c/slva477c.pdf)
- [TI 升壓功率級](https://www.ti.com/lit/an/slva372d/slva372d.pdf)
- [TI 四開關降升壓](https://www.ti.com/lit/an/slva535b/slva535b.pdf)
- [TI 回授補償](https://www.ti.com/lit/an/slva662/slva662.pdf)
- [TI 封裝熱參數](https://www.ti.com/lit/an/spra953d/spra953d.pdf)
- [Analog Devices 降壓 PCB 佈局](https://www.analog.com/en/resources/app-notes/an-1119.html)
- [Tektronix 浮動量測與人員防護](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection)
