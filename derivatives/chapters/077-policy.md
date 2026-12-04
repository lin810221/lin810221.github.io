# 可檢查的衍生商品風險備忘錄

讓讀者能從資料重建決策，而不只接受結論。

## 先理解這個問題

一份有用備忘錄先寫經濟曝險與目標，再列工具、條款、數量、估值與替代方案。接著說明情境、資金、對手與操作風險，最後指定限額、監控與退出責任。報告要能回答「如果假設改變，哪一個結論會先失效」。

## 定義、單位與條件

$$
\mathrm{Decision}=\operatorname{Policy}(\mathrm{exposure},\mathrm{cost},\mathrm{stress},\mathrm{funding},\mathrm{limits})
$$

這是一個決策依賴關係示意，不是可直接最佳化的金融定理。每個輸入必須有單位、期間、來源與責任；沒有確認資金或法律條件時，結論應維持有條件。

## 手算與情境判讀

下載的風險政策與三份CSV模板可填契約、情境、避險紀錄。若建議賣出買權來賺權利金，備忘錄須寫出上檔義務、負Gamma、追繳及退出方式，不能只填預期收入。

## 使用邊界與檢查

對模型未涵蓋項目直接列缺口及後續查證，避免用精確小數遮住重大未知。教材完成表示可獨立學習與重算，不表示任何讀者已獲得交易、會計或風控專業資格。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/58.svg" target="_blank" rel="noopener"><img src="assets/figures/58.svg" alt="決策備忘錄的五個必要問題；計算有解只是開始，還要有可確認的執行條件。" loading="lazy"></a><figcaption>計算有解只是開始，還要有可確認的執行條件。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「決策備忘錄的五個必要問題」：檢查缺哪一項會使建議無法執行。 再回答本單元問題：備忘錄最容易被忽略但會阻止交易的是什麼？</p></div>

**練習：**備忘錄最容易被忽略但會阻止交易的是什麼？

<details><summary>展開解析</summary>

常是未確認的可用資金、契約及法律條件或操作能力；計算有解不等於決策已具備執行條件。

</details>

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
