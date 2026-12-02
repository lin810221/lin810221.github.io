# MAE、RMSE與平均偏差

誤差指標對應決策目標；沒有一個分數在所有代價下都最佳。

## 先固定誤差方向
本課定義$e_i=y_i-\hat y_i$，因此正偏差表示低估。對$n$筆對齊的保留預測，
$$
\operatorname{MAE}=\frac1n\sum_i|e_i|,\quad
\operatorname{RMSE}=\sqrt{\frac1n\sum_i e_i^2},\quad
\operatorname{Bias}=\frac1n\sum_i e_i.
$$
誤差0、0、9的MAE是3，RMSE為$\sqrt{27}$。RMSE對大偏離較敏感；平均偏差可被正負誤差抵銷，不能單獨代表準確。
## 分數與最優點值
在相應期望存在時，平方損失以條件均值為理想最小化目標，絕對損失以條件中位數為目標。因此某方法在MAE較好、RMSE較差，不必然矛盾，可能是尾部與點目標不同。
比較時保留單位、原點、步長、序列權重與失敗處理；不同量級序列直接合併RMSE，會讓高量級支配結果。真正業務成本若非對稱或有容量門檻，還需對應分位數或明列決策損失，不能只因常用便選RMSE。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/22.svg" target="_blank" rel="noopener" aria-label="放大MAE與RMSE對大誤差的敏感度不同"><img src="assets/figures/22.svg" alt="三個誤差0、0、9，MAE3而RMSE約5.196。" loading="lazy"></a><figcaption>指標單位與原結果相同；比較不同序列尺度需合適標準化與權重。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「MAE、RMSE與平均偏差」：指出平方誤差為何讓大偏離更有影響。再回答：平均偏差接近零，可否宣稱預測很準？</p></div>

**練習：**平均偏差接近零，可否宣稱預測很準？

<details><summary>展開解析</summary>

不能。大量高估與低估可能抵銷；還需看絕對、平方誤差和分期、步長的分布。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py metrics`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/toolbox.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
