# GARCH：平方創新與前期變異的共同遞迴

持續性控制衝擊消退速度，也影響長期變異是否有限。

## GARCH1,1的定義
對標準化創新變異1的表示，
$$
h_t=\omega+\alpha\varepsilon_{t-1}^2+\beta h_{t-1},\quad
\omega>0,\ \alpha,\beta\ge0.
$$
若$\alpha+\beta<1$並有相應條件，無條件變異為
$$
\bar h=\frac{\omega}{1-\alpha-\beta}.
$$取0.1、0.1、0.8，長期變異為1；看到前期殘差3、前期變異1，下一個變異是1.8。
## 索引、初始化與尺度
本課`garch_variance`先輸出本期看到創新前的$h_t$，再用本期殘差更新下一期；不要把兩個時點顛倒。初始變異和回溯初始化也會影響有限樣本估計。
資料乘100時，變異尺度乘一萬，常數參數也應隨之改變；套件的rescale選項不能不加說明忽略。高持續性使遠期變異回復很慢，但不代表未來有同方向的均值變化。主專題以明列零均值、常態創新的合成GARCH做正式arch套件實測。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/50.svg" target="_blank" rel="noopener" aria-label="放大GARCH多步變異回到長期均衡"><img src="assets/figures/50.svg" alt="指定alpha加beta小於1，遠期變異回到omega除以1減持續性。" loading="lazy"></a><figcaption>這是零均值創新模型；均值有動態時，結果預測變異需另外處理。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「GARCH：平方創新與前期變異的共同遞迴」：比較短期衝擊與長期無條件變異。再回答：GARCH中的beta很大，是否表示未來結果均值會持續上升？</p></div>

**練習：**GARCH中的beta很大，是否表示未來結果均值會持續上升？

<details><summary>展開解析</summary>

不是。它描述條件變異的持續性，不直接決定結果或價格的方向。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py garch`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://bashtage.github.io/arch/univariate/forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
