## 先讀這張圖

![熱電偶以兩端溫度差相關的熱電勢工作，Pt100 需要激勵，應變規常以橋路讀差動電壓。](assets/figures/sensors.svg)

**讀圖任務**　在感測器選擇圖以力感測為例標出橋路激勵、差動讀值及共模所在。

## 從形變到電壓

在小形變、近線性量測範圍內，應變 $\epsilon$ 為長度的相對改變，$G_F$ 是應變規的規因數，$R$ 是原始電阻。單臂上端電阻增加 $\Delta R$，該臂下端及另一臂均為 $R$。橋路激勵 $V_{\rm ex}>0$。將輸出定義為未變臂中點電壓減去變動臂中點電壓，且 $|\Delta R|/R$ 很小時，有

$$
\frac{\Delta R}{R}=G_F\epsilon,\qquad
V_{\rm diff}\approx \frac{V_{\rm ex}}{4}G_F\epsilon
$$

$G_F=2$、500 微應變、$V_{\rm ex}=3\,\mathrm V$，輸出約 0.75 mV，兩個中點各在 1.5 V 附近。量程要能保留毫伏差動訊號，輸入共模也要在放大器支援區內。半橋與全橋的增益和溫度補償取決於哪個橋臂加入應變及其方向。

## 校零與負載史

橋路需要設定無載零點。尺度可用已知負載校準，另外檢查回程、蠕變和溫漂。應變貼片的方向與施力方向不符時，即使表頭解析度夠，也不能將輸出直接解釋為載重。加速度或壓電感測器則有不同的頻帶、供電與電荷轉換責任，先看動態要求再選。

## 練習與解析

橋路放大後飽和，但拆下重接短路輸入時正常。量兩個中點各自相對參考的電位，檢查不同載重下的共模及零點偏移。提高後端 ADC 位元數無法解除前級共模或輸出飽和。

## 驗收筆記

為選定感測器各列一個靜態、動態及安裝要求。若要替換器件，核對範圍、轉換模型、輸出阻抗與自熱，不能只看標稱靈敏度。 把儀器及檔位寫入量測記錄，並分開記錄假設、測到的值與仍需補驗的條件。

## 參考資料

[TI A Basic Guide to RTD Measurements，SBAA275A](https://www.ti.com/lit/an/sbaa275a/sbaa275a.pdf)、[NI 應變規量測](https://www.ni.com/en/shop/data-acquisition/sensor-fundamentals/measuring-strain-with-strain-gages.html)、[NIST ITS-90 熱電偶資料庫](https://www.nist.gov/publications/nist-60-nist-its-90-thermocouple-database)。圖解是課程原創簡化示意，資料查核日 2026-12-18。
