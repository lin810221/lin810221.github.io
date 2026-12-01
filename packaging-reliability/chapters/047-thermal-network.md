# 雙節點熱網路與能量守恆

把溫度當狀態、熱流當轉移、熱容當儲能，才能正確建立暫態模型。

## 在每個節點寫平衡

以接面和板端兩個物理節點，環境為零溫升參考，功率輸入接面：

$$
C_J\frac{d\theta_J}{dt}=P-\frac{\theta_J}{R_{top}}-\frac{\theta_J-\theta_B}{R_{JB}},
$$

$$
C_B\frac{d\theta_B}{dt}=\frac{\theta_J-\theta_B}{R_{JB}}-\frac{\theta_B}{R_{BA}}.
$$

$\theta$是相對環境溫升，$R$為正熱阻，$C$為正熱容。假設$R_{top}=8$、$R_{JB}=2$、$R_{BA}=10$，單位每瓦K；$C_J=2$、$C_B=12$，單位每K焦耳。5瓦固定功率的穩態接面升24K、板端升20K，上方流3瓦、板端流2瓦。

## 暫態需考慮儲能

初期輸入功率一部分儲存在節點，不能要求每一刻流到環境的熱都等於5瓦。把兩式相加，內部熱交換消掉，剩下總輸入、環境散熱與儲能變化；這是程式可檢查的守恆關係。PackageBench使用後向Euler解兩元線性方程，真正計算每個時間步。

模型假設固定參數、集總節點和固定環境，未描述三維熱點、材料非線性或輻射細節。能量守恆支持數值一致性，不足以證明這兩節點就代表任何真實封裝。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/35.svg" target="_blank" rel="noopener" aria-label="放大集總熱網路的溫度、熱流與儲能"><img src="assets/figures/35.svg" alt="接面與板各有熱容，透過熱阻耦合，環境為固定參考。" loading="lazy"></a><figcaption>PackageBench真正解離散能量方程，但未做三維FEA或材料校準。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「雙節點熱網路與能量守恆」：在兩節點各寫能量守恆；說明熱容不能當熱阻。再用本節條件回答：升溫初期流到環境的熱少於輸入功率，是否必定違反守恆？</p></div>

**練習：**升溫初期流到環境的熱少於輸入功率，是否必定違反守恆？

<details><summary>展開解析</summary>

不一定。差額可儲存在熱容中；需同時比較儲能變化與對外熱流。

</details>

## 選讀計算

完整解壓程式包，在 `examples` 執行 `python run_models.py transient`。模型使用明列的假設參數，核心閱讀不需程式；這不是實機、封裝製造或資格驗證。

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.ti.com/lit/an/spra953d/spra953d.pdf)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
