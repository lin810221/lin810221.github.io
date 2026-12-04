# 跳空、成本與離散避險誤差

連續模型的複製結論不能直接搬到實際成交。

## 先理解這個問題

價格在兩次觀察間跳躍，避險者無法在跳躍途中連續調股。負Gamma賣方尤其可能出現大幅曲率損失。提高頻率可減少部分擴散誤差，卻可能增加費用；若沒有更高頻資料，不能靠在同一價格間插值就宣稱完成真實高頻避險。

## 定義、單位與條件

$$
c_i=\eta|\Delta_i-\Delta_{i-1}|S_i,\quad R_i=V(S_i)-V(S_{i-1})-\Delta_{i-1}(S_i-S_{i-1})
$$

$\eta\ge0$ 為假設股票成交比例費，$R_i$ 是固定其他輸入時的非線性殘差；完整跨期結果還需時間、波動與利息。初始買股及最終清股也要各算一次費用。

## 手算與情境判讀

若持股從0.6降至0.2、股價80、費率0.25%，這次賣股費為0.08；賣股收到32不是全部獲利，而是部位轉成現金。跳躍情境應以完整選擇權重估看殘差。

## 使用邊界與檢查

本課案例使用12個月觀察點，稱定期調倉，絕不稱每日避險。未含買賣價差、價格衝擊、交易暫停與股票借券；若真實策略涉及這些條件，需另建執行模型與資金限制。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/30.svg" target="_blank" rel="noopener"><img src="assets/figures/30.svg" alt="同路徑下的調倉與成本；原創震盪路徑；12月觀察，非每日；成本含初始與最終清股。" loading="lazy"></a><figcaption>原創震盪路徑；12月觀察，非每日；成本含初始與最終清股。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「同路徑下的調倉與成本」：比較定期避險有費與零費淨值。 再回答本單元問題：調倉越頻繁一定越好嗎？</p></div>

**練習：**調倉越頻繁一定越好嗎？

<details><summary>展開解析</summary>

不一定。可能降低部分離散誤差但增加費用，跳空也未必能消除；需要相容高頻資料、可執行價格和總成本比較。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py hedge`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Options Industry Council：Understanding Options Greeks](https://www.optionseducation.org/advancedconcepts/understanding-options-greeks)。Greeks是條件敏感度；本課另外明列原始導數、百分點與每日單位，避免工具口徑混用。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
