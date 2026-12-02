# Split conformal、校準秩與時序限制

正確的秩修正很重要，但一般時間序列不會自動具備交換性。

## 絕對殘差分數的基本構造
模型先在獨立訓練部分擬合，再取得$n$個合適校準分數$s_i=|y_i-\hat y_i|$。對$0<\alpha<1$，使用
$$
k=\lceil(n+1)(1-\alpha)\rceil,\quad
q=s_{(k)},\quad C(x)=[\hat y(x)-q,\hat y(x)+q].
$$
若$k>n$，形式上需無限界，不能悄悄改取最大有限分數。9個分數、alpha0.2取第8個；3個分數、alpha0.1則沒有有限界。
## 保證依賴哪些條件
基本split conformal的有限樣本邊際覆蓋依校準與測試分數的交換性等條件，不保證每個條件族群或任意時間轉移下都精確。多步誤差相依、漂移和估參更新都可能破壞直接套用。
時序conformal、區塊或自適應方法可有不同假設與長期覆蓋目標，但不能用同一個簡單殘差分位數冒稱全部保證。本課只實作基本非負分數的修正秩，未執行完整ACI；正式應用需明列校準時窗、更新政策、步長與何種覆蓋承諾。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/55.svg" target="_blank" rel="noopener" aria-label="放大Conformal校準的秩有樣本數修正"><img src="assets/figures/55.svg" alt="9個誤差分數、alpha0.2時，修正秩8，半寬取第8個分數。" loading="lazy"></a><figcaption>一般時間序列不具自動exchangeability；需另驗時序假設和分期覆蓋。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「Split conformal、校準秩與時序限制」：說明小樣本高覆蓋可能需要無限界，而不是悄悄改成最大值。再回答：小樣本時修正秩大於校準分數數量，是否可直接取最大分數當成同樣有保證？</p></div>

**練習：**小樣本時修正秩大於校準分數數量，是否可直接取最大分數當成同樣有保證？

<details><summary>展開解析</summary>

不可以。那改變了構造；基本形式需無限界或承認無有限界，不能保留原承諾卻換算法。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py conformal`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://arxiv.org/abs/2106.00170)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
