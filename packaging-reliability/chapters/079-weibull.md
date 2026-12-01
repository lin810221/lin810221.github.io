# Weibull形狀、尺度與百分位壽命

特徵壽命、平均壽命與低百分位壽命各有不同定義。

## 兩參數Weibull的定義

在$t\ge0$、形狀$\beta>0$、尺度$\eta>0$的模型內：

$$
R(t)=\exp[-(t/\eta)^\beta],\qquad
h(t)=\frac{\beta}{\eta}(t/\eta)^{\beta-1}.
$$

$t>0$的密度為：

$$
f(t)=\frac{\beta}{\eta}(t/\eta)^{\beta-1}\exp[-(t/\eta)^\beta].
$$

$\beta<1$時危險率下降，等於1為恆定，大於1為上升；這些是分布特徵，不足以單獨證明某種物理機制。$\eta$處約63.2%已失效，並不是所有產品的平均壽命。

## 平均與低百分位

$$
E[T]=\eta\Gamma(1+1/\beta),\qquad
t_p=\eta[-\ln(1-p)]^{1/\beta},\quad0<p<1.
$$

假設$\beta=2$、$\eta=1500$小時，平均約1329小時，累積10%失效的時間約487小時。B10通常指這類10%失效百分位，但需確認文件定義及是否為信賴下限；不能把點估計直接叫保證壽命。

若資料來自混合機制、不同製程或不同任務，單一Weibull可能只是一個不恰當摘要。先看資料來源、設限和機制，再比較擬合、殘差與不確定量；一條直線看起來漂亮不是充分驗證。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/60.svg" target="_blank" rel="noopener" aria-label="放大Weibull形狀與尺度控制不同的壽命特徵"><img src="assets/figures/60.svg" alt="相同尺度下三種形狀參數生存曲線不同，在尺度時間皆約存活三成七。" loading="lazy"></a><figcaption>Weibull是分布假設；模型參數需附樣本、設限與不確定量。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「Weibull形狀、尺度與百分位壽命」：分辨特徵壽命與平均壽命；形狀也不能直接證明物理機制。再用本節條件回答：Weibull的尺度1500小時，是否就是平均壽命或保證最低壽命？</p></div>

**練習：**Weibull的尺度1500小時，是否就是平均壽命或保證最低壽命？

<details><summary>展開解析</summary>

都不是。尺度處累積失效約63.2%，平均還依形狀參數，個體壽命與信賴界限需另外定義。

</details>

## 選讀計算

完整解壓程式包，在 `examples` 執行 `python run_models.py weibull`。模型使用明列的假設參數，核心閱讀不需程式；這不是實機、封裝製造或資格驗證。

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
