# Basel資本、緩衝與當地實施

國際框架不等於每家機構只要達一個數字。

## 先理解這個問題

Basel框架為國際銀行監理提供共同標準，包含資本品質、RWA、槓桿、流動性與揭露等。基本下限之外，還有緩衝、系統重要性、個別監理加成與當地規則。國際文本發布與地方生效是不同時間，不能只從網頁數字判定合規。

## 定義、單位與條件

$$
\mathrm{CET1\ ratio}=\frac{K_{\mathrm{CET1}}}{\mathrm{RWA}},\qquad \mathrm{Total\ capital\ ratio}=\frac{K_{\mathrm{total}}}{\mathrm{RWA}}
$$

分子須符合各層資本資格與扣除，RWA須完整計算。官方基本下限包括CET1 4.5%、Tier1 6%、總資本8%，但這些不是所有緩衝和加成後的完整要求，也不是本課玩具權益比率。

## 手算與情境判讀

某銀行總資本剛達8%，仍可能未滿足CET1組成、保留緩衝、個別要求或流動性標準。反過來，帳面權益比率高也不代表已通過全部監理分類與風險計算。

## 使用邊界與檢查

本課引用查核日官方框架理解結構，不列臺灣所有機構當期法規門檻。實際研究須保存條文版本、生效日、適用機構與主管機關；不能把教材算例當監理意見。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/47.svg" target="_blank" rel="noopener"><img src="assets/figures/47.svg" alt="監理的分子、分母與多重要求；國際基本標準和機構實際完整要求不同，教學比率不作合規判斷。" loading="lazy"></a><figcaption>國際基本標準和機構實際完整要求不同，教學比率不作合規判斷。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「監理的分子、分母與多重要求」：不能以一個8%數字取代全部條件。 再回答本單元問題：總資本比率8%能否直接宣布全面合規？</p></div>

**練習：**總資本比率8%能否直接宣布全面合規？

<details><summary>展開解析</summary>

不能。還須核對資本組成、緩衝、加成、其他比率及當地規範，且計算口徑要正確。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py ratios`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS：Basel Framework, Risk-based Capital](https://www.bis.org/committees/bcbs/basel-framework/standard/rbc)。核對國際資本框架，最低標準、緩衝與個別加成分開。各地法規與生效期另查；案例權益並非CET1、RWA權重全為假設。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
