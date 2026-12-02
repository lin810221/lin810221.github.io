# 多步波動預測與結果變異

innovation variance和結果預測誤差變異，只有在某些均值模型下才相同。

## 解析多步變異
已知下一期條件變異$h_{T+1\mid T}$，GARCH1,1在相應條件下有
$$
h_{T+h\mid T}=\bar h+(\alpha+\beta)^{h-1}
(h_{T+1\mid T}-\bar h),\qquad h\ge1.
$$
若持續性小於1，遠期回到$\bar h$。這是對未來條件變異的期望，不是對每個未來實現都固定的變異路徑。
## 均值動態會傳播創新
若結果還有AR等均值動態，多步結果預測誤差會累積不同創新的反應，因此軟體的`variance`與`residual_variance`可能不同。零均值模型下可相同，本課專題正好使用這個清楚的特例，並以測試核對。
arch的解析、模擬與bootstrap預測支援範圍依模型不同；例如非線性波動遞迴的多步解析未必存在。要核對horizon、資料索引、對齊方式和方法，不能把某個模型能用的選項直接套到所有波動模型。專題保存收斂旗標、參數與12步變異，不假稱產生所有結果尾部分位數。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/51.svg" target="_blank" rel="noopener" aria-label="放大arch9實算保留參數與收斂狀態"><img src="assets/figures/51.svg" alt="原創1200點GARCH資料估計後的12步條件變異。" loading="lazy"></a><figcaption>只在合成零均值常態GARCH示範；Student-t或EGARCH區間不能照搬。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「多步波動預測與結果變異」：檢查參數範圍、創新尺度與收斂，再談預測。再回答：零均值GARCH的兩種變異輸出相同，是否表示任何AR-GARCH模型都相同？</p></div>

**練習：**零均值GARCH的兩種變異輸出相同，是否表示任何AR-GARCH模型都相同？

<details><summary>展開解析</summary>

不表示。均值動態會讓多步結果誤差累積創新，應核對residual variance與結果variance的定義。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py volatility`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://bashtage.github.io/arch/univariate/forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
