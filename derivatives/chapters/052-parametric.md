# 常態VaR、ES與線性曝險

常態假設在哪裡成立，要明白寫出來。

## 先理解這個問題

若損失可近似常態，VaR和ES有簡潔公式；若組合對因子近似線性，還可從共變異估計損失標準差。選擇權具有曲率，尾端與波動變動可能破壞線性常態近似，所以公式方便不等於適用所有持倉。

## 定義、單位與條件

$$
L\sim\mathcal N(\mu_L,\sigma_L^2),\quad \operatorname{VaR}_{\alpha}=\mu_L+z_{\alpha}\sigma_L,\quad \operatorname{ES}_{\alpha}=\mu_L+\frac{\phi(z_{\alpha})}{1-\alpha}\sigma_L
$$

$z_\alpha=N^{-1}(\alpha)$，$\sigma_L\ge0$，所有參數對應相同期間與貨幣。當標準差為零，分布退化於均值，兩量都等於均值；負均值不必強制截零。

## 手算與情境判讀

均值0、損失標準差10、95%水準，VaR約16.4485，ES約20.6271。這是常態模型的條件數值，不是從真實選擇權市場測得，更不是最大可能損失。

## 使用邊界與檢查

若用平方根時間換算，需要獨立穩定增量與一致部位等條件；波動叢聚、厚尾及非線性部位都可能使它失準。應與完整重估與壓力情境並列，而非只選較小的數字。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/39.svg" target="_blank" rel="noopener"><img src="assets/figures/39.svg" alt="離散ES只取足尾端質量；尾端平均中，損40貢獻32，損10貢獻2；合計34，邊界只取5%機率。" loading="lazy"></a><figcaption>尾端平均中，損40貢獻32，損10貢獻2；合計34，邊界只取5%機率。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「離散ES只取足尾端質量」：解釋為何不是10與40直接平均。 再回答本單元問題：95%常態ES20.6可否當成最壞會損20.6？</p></div>

**練習：**95%常態ES20.6可否當成最壞會損20.6？

<details><summary>展開解析</summary>

不能。它是該常態模型下最差5%尾端的平均，分布仍有更大的損失，也可能不符合實際厚尾。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py normal`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
