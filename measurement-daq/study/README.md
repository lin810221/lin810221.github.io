# 電子量測、感測器與資料擷取學習包

解壓後包含 12 張原創圖解與[量測鏈驗收表](acceptance.md)。建議先從儀器與接線開始，再進入前端與 ADC。做完取樣與混疊面板，使用離線程式比較校準、校準後漂移與資料缺失。

## 官方資料

查核日期為 2026-12-18。RTD 接法與模型參考 TI SBAA275A，ADC 量程參考 ADS111x 資料表。量測不確定度和判定則對照 BIPM 的 GUM、GUM-6 和 JCGM 106。專題採低壓合成資料，是在已知模型下示範如何保存證據、傳播不確定度並追查錯誤。

- [BIPM／JCGM 計量指南](https://www.bipm.org/en/committees/jc/jcgm/publications)
- [TI RTD 量測指南](https://www.ti.com/lit/an/sbaa275a/sbaa275a.pdf)
- [TI ADS111x 資料表](https://www.ti.com/lit/ds/symlink/ads1115.pdf)
- [Analog Devices 取樣與混疊](https://www.analog.com/media/en/training-seminars/tutorials/MT-002.pdf)
- [NI 類比訊號的接線和雜訊](https://www.ni.com/en/shop/data-acquisition/measurement-fundamentals/field-wiring-and-noise-considerations-for-analog-signals.html)
- [Tektronix 探測方式](https://www.tek.com/en/documents/application-note/probing-techniques-accurate-voltage-measurements-power-converters-oscillos)
