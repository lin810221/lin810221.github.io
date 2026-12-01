# 來源、版本、實測與下一步

經典方法、線上修訂、開發稿和本次實測日期分開記錄，才能知道教材依據是什麼。

## 原作者與正式文獻
本課核對Hernán與Robins的What If作者頁、Pearl的2009因果概述、Cunningham第一版Mixtape，以及DR、DML、現代DiD、RD、IV、中介、干擾、目標試驗與敏感度原始方法。完整連結和年份見`study/sources.md`。文字、72張SVG、題目和程式皆原創整理，不是外部教材翻譯或圖片重製。
2026-12-01作者頁的What If最新連結檔名為`hernanrobins_WhatIf_19aug26.pdf`，頁面仍提供原始2020引用；本課不將檔名修訂直接叫成新的正式出版版次。Cunningham目前Remix第二版線上頁明列work-in-progress，與穩定第一版及正式論文分開參照，不包裝成已定稿版本。
## 軟體與實測界線
當日Python正式穩定版為3.15.2，獨立環境實際通過80個核心測試，18個CLI入口，CausalBench產出10CSV、摘要與雜湊。核心無第三方相依；未宣稱DoWhy、EconML、causal forest、TMLE、正式RBC RD或弱IV區間已執行。
網頁使用本機KaTeX靜態排版，讀者不需自行安裝LaTeX。下載學習包包含96題、解析、名詞表與72圖；程式包可乾淨解壓重跑。UTF-8、公式、來源對應、DOM互動與SVG預覽各自驗收，真實瀏覽器版面需另有可連線環境。
可跨讀[應用統計](../applied-statistics/index.html)、[經濟學](../economics/index.html)、[實證健康與醫學研究判讀](../evidence-health/index.html)及[公共衛生](../public-health/index.html)。更專門的縱向、因果發現或政策學習可作未來課程規劃，這些方向不被標成此課已完成的完整軟體實作。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/67.svg" target="_blank" rel="noopener" aria-label="放大完整分析先定目標，再把假設連到可估式"><img src="assets/figures/67.svg" alt="研究規格、識別式、估計器、診斷與可重現報告依序檢查。" loading="lazy"></a><figcaption>工作流程圖不是自動批准系統；沒有識別時也可明確報告關聯、界限或需要的額外資料。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「來源、版本、實測與下一步」：用自己的問題填一份分析規格，不以套件預設取代科學問題。再用本節條件回答：線上作者頁有新的PDF檔名，是否可以直接宣稱是新的正式出版版次？</p></div>

**練習：**線上作者頁有新的PDF檔名，是否可以直接宣稱是新的正式出版版次？

<details><summary>展開解析</summary>

不可以。應分開記錄作者頁修訂連結、原引用、正式版次與查核日；開發稿也需明列狀態。

</details>

## 方法來源與適用界線

[原作者或正式方法來源](https://miguelhernan.org/whatifbook)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
