# 厚尾、標準化t與非對稱波動

分布假設和變異動態都會影響尾部，不應只把常態分位換個名稱。

## t分布的尺度必須核對
普通自由度$\nu>2$的Student-t變異為$\nu/(\nu-2)$；若作變異1的標準化創新，需用
$$
z=\sqrt{(\nu-2)/\nu}\,t_\nu.
$$
直接把普通t的分位乘$\sqrt h$，若模型原本使用標準化t，尺度便不一致。更低自由度可能沒有有限變異，也不能照套二階矩公式。
## 非對稱與高階預測
EGARCH等模型可對正負標準化創新給不同反應，並在log變異上建模；GJR等則在平方殘差旁加入符號指標。參數限制與解析預測能力各有不同，不以一個GARCH公式概括全部。
極端分位的驗證樣本很少，尾部區間、參數不確定性與轉折都需另外檢查。金融風險的VaR、ES還涉及損失方向和多期加總，可在後續金融計量課獨立展開。本課實測常態零均值GARCH，這裡說明其他分布和非對稱模型的必要尺度，沒有宣稱全部已訓練。

## EGARCH的對數變異模型
一種明列符號慣例為
$$
\log h_t=\omega+\beta\log h_{t-1}
+\alpha(|z_{t-1}|-\mathbb E|z|)+\gamma z_{t-1}.
$$
$z$為指定標準化創新，絕對值項與符號項分工不同；正負衝擊可有不對稱反應。對數表示讓$h_t$正，但不等於任意參數都有有限無條件變異；log狀態的穩定與指數回轉矩存在也需另檢查。本課沒有實際估計此模型。
## GJR的指標變異模型
另一種常見表示是
$$
h_t=\omega+\alpha\varepsilon_{t-1}^2
+\gamma\mathbf1\{\varepsilon_{t-1}<0\}\varepsilon_{t-1}^2+\beta h_{t-1}.
$$
基本非負性可要求$\omega>0,\beta\ge0,\alpha\ge0,\alpha+\gamma\ge0$；若創新對稱、變異1且有相應獨立性，常見有限二階矩條件是$\alpha+\gamma/2+\beta<1$。例如同樣絕對大小，負創新比正創新多出$\gamma\varepsilon^2$的影響，不能沿用普通GARCH的持續性公式而不加條件。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/51.svg" target="_blank" rel="noopener" aria-label="放大arch9實算保留參數與收斂狀態"><img src="assets/figures/51.svg" alt="原創1200點GARCH資料估計後的12步條件變異。" loading="lazy"></a><figcaption>只在合成零均值常態GARCH示範；Student-t或EGARCH區間不能照搬。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「厚尾、標準化t與非對稱波動」：檢查參數範圍、創新尺度與收斂，再談預測。再回答：模型使用變異1的標準化t，能否直接用未縮放的普通t分位乘條件標準差？</p></div>

**練習：**模型使用變異1的標準化t，能否直接用未縮放的普通t分位乘條件標準差？

<details><summary>展開解析</summary>

不能。需核對自由度與標準化尺度，否則尾部分位會產生系統性尺度錯誤。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://bashtage.github.io/arch/univariate/forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
