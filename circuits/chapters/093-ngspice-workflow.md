# ngspice47：網表、控制命令與獨立驗算

使用正式版本、固定網表和有單位的誤差紀錄。

## 正式工具與教材日期

本課查核日2026-11-30，使用ngspice正式47版，官方發布紀錄為2026-08-11；不採尚未正式的開發分支。各平台從官方下載頁選相應安裝包，程式下載包不附執行檔，也不自動下載或執行不明網表。

## 最小網表

```text
* twelve-volt divider
V1 in 0 DC 12
R1 in out 1k
R2 out 0 2k
.op
.end
```

第一行是標題，節點0為參考，元件名稱首字母決定種類。電壓源正端在前、負端在後；電流源第一端到第二端為正。單看節點字串名稱不會自動建立物理接地。

## 分析種類

`.op` 求DC工作點，`.ac` 求指定頻率的線性化響應，`.tran` 求時域演進。`AC 1` 與暫態 `SIN` 振幅定義不同，`.tran` 是否先求工作點也影響初始狀態。固定案例控制區寫出帶欄名資料，再由比較程式讀回，不靠人工看圖判斷通過。

## 執行交叉驗證

```powershell
.venv\Scripts\python.exe spice_compare.py --ngspice C:\tools\ngspice\bin\ngspice.exe --report spice-report.json
```

路徑依實際安裝調整；有空白時加引號。工具先檢查版本，再對十四個隨附可信網表執行，使用暫存目錄與逾時限制。最大誤差以 $e_{max}=\max|y_{num}-y_{ref}|$ 定義，每個觀測量保留單位和個別界限。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/48.svg" target="_blank" rel="noopener" aria-label="放大ngspice47：網表、控制命令與獨立驗算圖解"><img src="assets/figures/48.svg" alt="手算、獨立MNA與ngspice47互相比對；實體硬體量測另外列條件。" loading="lazy"></a><figcaption>三條驗證路線各自提供證據。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「ngspice47：網表、控制命令與獨立驗算」讀圖：逐項寫下每條驗證路線能證明與仍未證明的事。接著回答：SPICE 的1M為何不應拿來表示一兆歐姆？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**SPICE 的1M為何不應拿來表示一兆歐姆？

<details><summary>展開解析</summary>

SPICE字尾大小寫不按一般SI直覺，`M` 是毫，兆要寫 `Meg`；本課有固定網表驗證差異。

</details>

## 來源與使用界線

[對應基礎教材或官方文件](https://ngspice.sourceforge.io/docs/ngspice-47-manual.pdf)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
