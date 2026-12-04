# 保護性賣權與到期地板

保住到期價值需要付出權利金。

## 先理解這個問題

持有標的並買入相同數量賣權，可在到期提供特定履約價的價值地板。這個地板說的是到期標的加選擇權付款，不是今天投入資金的保本承諾，也不處理賣權賣方違約。較高地板、較長期限或較高隱含波動通常會提高保護成本。

## 定義、單位與條件

$$
W_T=S_T+\max(K-S_T,0)=\max(S_T,K),\quad \Pi_T=W_T-(S_0+P_0)e^{rT}
$$

$S_0$ 為初始現價，$P_0$ 是賣權成本，$K$ 為到期地板；假設無股利、借貸率相同、乘數1且持有至到期。若標的有收入，須另外記錄並移到共同日期。

## 手算與情境判讀

現價100、賣權成本7、地板100，到期標的跌到70，合併付款仍100。但若不計利息，初始已花107，淨損7；計入利息則更低，不能稱「完全不會賠」。

## 使用邊界與檢查

保護須與資產、期限及數量相符。中途出售、展期或改變履約價都會改寫結果，保護期間內仍有現金占用與交易對手問題；應先定義保護什麼再選契約。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/13.svg" target="_blank" rel="noopener"><img src="assets/figures/13.svg" alt="保護性賣權的到期地板；履約地板100；尚未扣資產、賣權成本與融資。" loading="lazy"></a><figcaption>履約地板100；尚未扣資產、賣權成本與融資。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「保護性賣權的到期地板」：指出地板和初始投入的差別。 再回答本單元問題：到期地板100為何不等於投資保本？</p></div>

**練習：**到期地板100為何不等於投資保本？

<details><summary>展開解析</summary>

地板限制到期合併付款；初始買入資產及保護的成本、利息與費用可能超過100。

</details>

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
