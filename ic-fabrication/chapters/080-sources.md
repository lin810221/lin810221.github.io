# 來源、版本、模型界線與後續路線

把製造原理、近期進展與實作證據分開，課程才能可靠更新。

## 查核與教材來源

查核日期2026-12-01。Berkeley EE143課綱與公開經典模組支撐製造主線，保留原文件年份；ASML官方資料核對微影、DUV、EUV與NA原理，IBM和imec公開研究補先進結構、選擇蝕刻與整合。NIST工程統計手冊支撐SPC、能力與DOE方法。

近期進展只用可取得官方資料，不把目標年、廠商發布和全產業量產混在一起。未公開recipe、工具設定與尺寸保留未知；本課圖為原創機制剖面，不複製廠商圖片冒稱量測。

## 版本與實際驗證

本次查核Python官方最新版為3.15.2，並實際執行46項測試與FabFlowBench。圖解、模型、程式包與學習包各有用途；數值分析通過不代表晶圓製造、設備或製程TCAD已驗證。

課文LaTeX原稿由本地KaTeX與字型顯示。學習包有80題、解析、名詞表、來源和60張可編輯圖。版本與限制列在`study/versions.json`，原始分析證據在程式包verification。

可跨讀[半導體物理與元件](../semiconductors/index.html)、[電子學](../analog-electronics/index.html)與[數位邏輯](../digital-logic/index.html)。封裝、可靠度和VLSI在清單有獨立規劃，尚未完成的不放失效入口；本課已保留理解製造所需的界面和驗收基礎。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/58.svg" target="_blank" rel="noopener" aria-label="放大FabFlowBench資料與實際分析"><img src="assets/figures/58.svg" alt="18筆合成DOE進入QR擬合，再用保留點檢查與共同規格求窗口。" loading="lazy"></a><figcaption>程式、資料字典、CSV、來源雜湊與下載包一併提供。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「來源、版本、模型界線與後續路線」：分辨合成真值、加入的擾動、擬合值和實際量測。再檢查：為何真實製造驗證和本課數值測試必須分開記錄？</p></div>

**練習：**為何真實製造驗證和本課數值測試必須分開記錄？

<details><summary>展開解析</summary>

它們驗不同問題：數值測試檢查指定模型與資料方法，實際製造還需工具、材料、流程、晶圓、統計與可靠度證據。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www.python.org/downloads/source/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
