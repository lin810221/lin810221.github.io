# LCR與NSFR：短期壓力和穩定資金

比率的期間與合格分類是定義的一部分。

## 先理解這個問題

LCR關注30日壓力下合格高品質流動資產能否支持淨流出，NSFR關注較長期資產與資金結構。兩者不能互相替代，也不能用帳上所有證券當HQLA，或把期待中的央行借款當已確認契約流入。

## 定義、單位與條件

$$
\mathrm{NCO}=O-\min(I,0.75O),\quad \mathrm{LCR}=\frac{\mathrm{HQLA}}{\mathrm{NCO}},\qquad \mathrm{NSFR}=\frac{\mathrm{ASF}}{\mathrm{RSF}}
$$

$O,I\ge0$ 為依規則估的30日流出入，採一般流入上限；HQLA、ASF及RSF均應先依正式分類、權重與限制計算。兩分母須正，零分母在本工具標未定義，未處理特殊監理申報慣例。

## 手算與情境判讀

假設已認定HQLA30、流出100、流入90，上限只准抵75，淨流出25，LCR120%；若不套上限會錯算300%。另給ASF95、RSF100，NSFR95%，兩指標回答不同期間問題。

## 使用邊界與檢查

國際框架一般以100%為相應要求基準，但壓力使用、例外與當地實施要讀具體規則。本課只算給定合格輸入，不完成全表分類、正式申報或合規判定。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener"><img src="assets/figures/24.svg" alt="資本與流動性：不同分母、不同期間；準備金玩具權重0；比率只算已給定輸入，不完成監理分類或合規判定。" loading="lazy"></a><figcaption>準備金玩具權重0；比率只算已給定輸入，不完成監理分類或合規判定。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「資本與流動性：不同分母、不同期間」：把RWA、LCR和NSFR的條件分開。 再回答本單元問題：為何流入90不能全抵流出100？</p></div>

**練習：**為何流入90不能全抵流出100？

<details><summary>展開解析</summary>

在此一般LCR規則下，流入最多抵流出75%，所以抵75、淨流出25；特定例外需另查正式規範。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py lcr`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS：Liquidity Coverage Ratio](https://www.bis.org/committees/bcbs/basel-framework/standard/lcr?allChapters=true)。核對30日壓力、HQLA與一般75%流入上限；課程比率只用已給定合格輸入，未完成監理分類與正式申報。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
