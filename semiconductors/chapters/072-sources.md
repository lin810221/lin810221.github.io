# 來源、版本與後續學習路線

建立能持續更新的原理基礎，同時保留每次實作的可重現版本。

## 官方來源分工

本次查核日期2026-11-30。NIST CODATA2022提供物理常數；官方資料庫仍以2022調整值為最新可用值，年份不是下載年份。MIT6.012與Chenming Hu的2010教材支撐經典原理，MIT6.772提供化合物與光電主題；不把經典出版年改成2026新版。

近期結構依IEEE IRDS可取得章節與官方現況核對；2026目錄持續發布，未公開部分保留未知。功率SOA參照TI原廠教材，具體器件使用仍須回到相應最新資料表。

## 實作版本與證據

本次標準函式庫程式實際用Python3.15.2，官方發布日2026-10-25。網頁沿用本地KaTeX與字型，無需CDN；公式原稿保留LaTeX，章節Markdown可編輯。圖為54張原創SVG，示意、解析模型曲線與實際Poisson結果分開標示。

`study/versions.json`列版本與限制；`examples/verification/summary.json`保留實際求解摘要；學習包有72題、解析、名詞表與來源。來源雜湊以CRLF轉LF後計算以跨平台比對；輸出manifest則對原始位元組計算。

## 接下來怎麼讀

想接電路可讀[電路學](../circuits/index.html)與[電子學](../analog-electronics/index.html)；想看功能抽象可讀[數位邏輯](../digital-logic/index.html)。製程、VLSI、RTL和FPGA在課程清單有各自位置，未完成者不提供假連結。先把能帶、電荷、電場與電流方向講清楚，再挑一個元件做完整模型卡和可否定的比較，會比只背方程更有用。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/54.svg" target="_blank" rel="noopener" aria-label="放大網格收斂：接近更細參考解"><img src="assets/figures/54.svg" alt="三個網格的電位最大差異，參考為2049節點，誤差隨網格細化下降。" loading="lazy"></a><figcaption>同一模型、同一區域與邊界；實際CSV可重新計算。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「來源、版本與後續學習路線」：讀出參考解的有限性；說明本圖證明數值收斂而非真實元件精度。接著回答：更新課程時為何要同時記錄查核日期、出版年與實作版本？</p></div>

**練習：**更新課程時為何要同時記錄查核日期、出版年與實作版本？

<details><summary>展開解析</summary>

查核日期表示何時確認，出版年標示知識來源，實作版本確保重現；三者解決不同問題，不能互相替代。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.python.org/downloads/release/python-3152/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
