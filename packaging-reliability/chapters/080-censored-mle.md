# 保留右設限的Weibull最大概似

未失效樣本以存活機率進入概似，會改變可支持的參數。

## 概似對應實際觀察

對確切失效與獨立右設限，兩參數模型的概似為：

$$
L(\beta,\eta)=\prod_i f(t_i)^{\delta_i}R(t_i)^{1-\delta_i}.
$$

設限項是活到$t_i$的機率，不能刪掉，也不能改成密度。令$r=\sum_i\delta_i>0$，固定形狀後的尺度解為：

$$
\widehat\eta^\beta=\frac{\sum_i t_i^\beta}{r}.
$$

程式將尺度消去，對形狀的score用有界二分法求根，使用對數權重減少大時間數值的溢位。至少兩個失效只是本實作的最低條件，並不保證統計精度；沒有可識別的有限解時會拒絕假擬合。

以固定時間單位$t_0$讓對數無因次，形狀方程為：

$$
0=\frac1\beta+\frac1r\sum_i\delta_i\ln(t_i/t_0)
-\frac{\sum_i t_i^\beta\ln(t_i/t_0)}{\sum_i t_i^\beta}.
$$

相同$t_0$只會在兩個對數平均中互相抵消；本實作支持的形狀搜尋範圍是0.02至100，不把落在範圍外或不可識別的結果偽裝成成功。

## 用專題看刪除設限的影響

64個合成樣本包含32個確切失效和32個右設限，實算尺度約1571小時；錯誤刪掉設限後約945小時。這展示樣本資訊改變估計，不能概括說所有資料的偏差都一樣。兩個擬合使用不同資料集合，其原始概似值也不能直接拿來比誰較好。

數值score接近零只支持最佳化一致性。要支持真實壽命預測，還需樣本、設限機制、模型選擇、失效機制與信賴區間；本課合成專題沒有完成那些產品驗證。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/60.svg" target="_blank" rel="noopener" aria-label="放大Weibull形狀與尺度控制不同的壽命特徵"><img src="assets/figures/60.svg" alt="相同尺度下三種形狀參數生存曲線不同，在尺度時間皆約存活三成七。" loading="lazy"></a><figcaption>Weibull是分布假設；模型參數需附樣本、設限與不確定量。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「保留右設限的Weibull最大概似」：分辨特徵壽命與平均壽命；形狀也不能直接證明物理機制。再用本節條件回答：兩次擬合一個刪掉設限、一個保留設限，能直接用原始log-likelihood大小選較好者嗎？</p></div>

**練習：**兩次擬合一個刪掉設限、一個保留設限，能直接用原始log-likelihood大小選較好者嗎？

<details><summary>展開解析</summary>

不能。資料集合與觀察問題不同，原始值不可直接比較；應使用正確概似並檢查模型和資料假設。

</details>

## 選讀計算

完整解壓程式包，在 `examples` 執行 `python run_models.py fit`。模型使用明列的假設參數，核心閱讀不需程式；這不是實機、封裝製造或資格驗證。

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
