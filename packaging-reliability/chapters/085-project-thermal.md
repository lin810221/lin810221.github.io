# PackageBench：執行雙節點熱分析

先用可檢查的能量方程建立可信的計算，再討論模型能否代表真實封裝。

## 取得與執行完整程式包

下載[模型與專題程式](examples.zip)，完整解壓，在 `examples` 以Python3.15.2執行。只用標準函式庫，不需網路、GPU、API Key或實機。若只想讀圖，可先看[驗證紀錄](examples/VERIFICATION.md)與圖解學習包。

```bash
python test_examples.py
python run_models.py --list
python packagebench.py --output reports/my-run
```

輸出資料夾必須不存在，避免覆寫既有報告。專題一次產生熱、壽命和測試三組分析；每個CSV的欄位與單位見[資料字典](examples/DATA_DICTIONARY.md)。

## 熱分析要檢查的結果

固定環境、5瓦輸入與明列二節點參數，600秒、2秒步長得到301筆記錄。以離散平衡檢查：

$$
E_{in}-E_{out}-C_J\theta_J-C_B\theta_B\approx0.
$$

其中散熱能量按每步末熱流積分，與後向Euler一致。程式另以4、2、1秒步長和0.5秒參考比較；差異逐步縮小，長時間也接近24K解析穩態。能量誤差與時間誤差需要分開，不可用很小殘差替代收斂。

這些是實際執行過的方程求解。材料和熱路仍是教學假設，沒有實測熱像、三維FEA或封裝校準，不能把24K寫成某個產品性能。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/64.svg" target="_blank" rel="noopener" aria-label="放大PackageBench：真正求解的雙節點熱暫態"><img src="assets/figures/64.svg" alt="圖線來自實際執行的後向Euler節點方程，接面與板端溫升可重算。" loading="lazy"></a><figcaption>假設參數、301筆時間記錄與離散能量守恆已驗證；非實測熱像。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「PackageBench：執行雙節點熱分析」：用CSV核對一個時間點，並比較時間步長縮小後的變化。再用本節條件回答：報告中的24K溫升是實際封裝量測值嗎？</p></div>

**練習：**報告中的24K溫升是實際封裝量測值嗎？

<details><summary>展開解析</summary>

不是。它是明列假設熱網路的解析穩態尺度；程式實算暫態並檢查守恆和步長，未校準產品。

</details>

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.ti.com/lit/an/spra953d/spra953d.pdf)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
