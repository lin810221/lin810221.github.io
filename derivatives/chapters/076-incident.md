# 異常報價、模型失效與事故應變

先控制新風險，再保存證據與恢復流程。

## 先理解這個問題

當價格大幅異常、模型無法收斂、對帳不平或資金不足，流程應能暫停新增風險、通知責任人、確認部位並保存資料版本。不能一律沿用昨日值而沒有標記，也不應反覆重跑直到出現看似正常結果才刪掉失敗紀錄。

## 定義、單位與條件

$$
\mathrm{Reconciliation\ gap}=\mathrm{internal\ cash}-\mathrm{confirmed\ external\ cash}
$$

兩者需是同帳戶、幣別、日期與已交割狀態；差額為排查入口，不直接判定是損失、詐欺或模型錯誤。未確認現金不能移入已確認可用欄位。

## 手算與情境判讀

若內帳現金20、外部確認12，差8可能來自未入帳付款、時差或重複記錄。先凍結依賴那8的付款安排、核對交易與時點，再決定修正；不能先借記收益讓帳平。

## 使用邊界與檢查

事故紀錄列觸發、影響、暫停措施、回復條件與後續改善。教學計算器的未定義狀態只是提示，真正機構流程需有權限與人工確認，不能靠頁面綠色標記自動恢復交易。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/57.svg" target="_blank" rel="noopener"><img src="assets/figures/57.svg" alt="模型差距與事故流程；差額不是自動等於損失；模型價格區間也不是統計保證。" loading="lazy"></a><figcaption>差額不是自動等於損失；模型價格區間也不是統計保證。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「模型差距與事故流程」：區分數值差異、真價與對帳差額。 再回答本單元問題：對帳差8能直接當成實際虧損嗎？</p></div>

**練習：**對帳差8能直接當成實際虧損嗎？

<details><summary>展開解析</summary>

不能。先查時點、交割、漏項與重複；在原因確認前，應保留差異並限制依賴未確認資金的行動。

</details>

## 來源與適用範圍

[CME：Margin, Know What Is Needed](https://www.cmegroup.com/education/courses/introduction-to-futures/margin-know-what-is-needed)。官方交易教育核對初始、維持與補款概念；教材保證金全為假設，實際規則、時點及券商加收另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
