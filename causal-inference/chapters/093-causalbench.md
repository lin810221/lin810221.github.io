# CausalBench：兩種分派、同一族群與已知真值

專題從明列DGP開始，讓估計目標、資料資訊和有限誤差可以逐項對照。

## 生成模型與資料界線
兩個二元基線$X,W$各以0.5獨立生成。觀察分派使用
$$
e(X,W)=0.15+0.45X+0.10W,\qquad
\tau(X,W)=1+X+0.5W.
$$
未處置結果為$10+4X+2W+0.2XW$加獨立、依$X$變異的常態噪音，處置結果另加$\tau(X,W)$。因此族群ATE1.75、ATT約2.044118、ATO約1.848039。
另外生成2400位獨立隨機分派資料，接受機率0.5；觀察資料也2400位，兩個種子分開保存。`cohort.csv`有兩種來源與oracle欄位，但估計器只讀`id`、`x`、`w`、`a`、`y`副本，不讀oracle。
## 獨立執行
完整解壓程式包，在`examples`執行：
```bash
python -m unittest discover -s . -p test_examples.py -v
python run_models.py --list
python causalbench.py --output reports/my-causalbench
```
輸出路徑必須不存在，避免覆寫既有分析；不需要網路、API金鑰或第三方套件。實際基準Python3.15.2，80個核心測試、18個模型入口，輸出10份CSV、摘要與雜湊。
主結果保留實際抽樣差異：粗關聯約4.133，g計算和AIPW約1.833，隨機組間差約1.630。不是所有有效估計都剛好等於真值；oracle只能在此合成世界用於核對，不能在真實資料中偷偷代入。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/70.svg" target="_blank" rel="noopener" aria-label="放大CausalBench把粗比較與已知真值並排核對"><img src="assets/figures/70.svg" alt="2400位觀察與2400位隨機合成單位使用同一族群DGP，估計仍有有限波動。" loading="lazy"></a><figcaption>只在合成DGP知道完整真值；AIPW的95%常態近似區間不代表單次必含真值。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「CausalBench：兩種分派、同一族群與已知真值」：把4.13的粗差、約1.83的AIPW與1.75真值放回各自的目標和抽樣條件。再用本節條件回答：為何專題保留oracle欄位，卻先建立不含它的估計資料副本？</p></div>

**練習：**為何專題保留oracle欄位，卻先建立不含它的估計資料副本？

<details><summary>展開解析</summary>

oracle讓模擬可核對真值，但真實分析拿不到每人反事實；分開副本可防估計器偷用答案。

</details>

## 方法來源與適用界線

[原作者或正式方法來源](https://www.python.org/downloads/release/python-3152/)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
