# 功率MOSFET、體二極體與IGBT

通道、漂移區、少數儲存與寄生結構必須一起看。

## 垂直功率MOS的多個電阻

功率MOS以閘控制通道，但耐壓主要由漂移區與場分布支撐。體區與漂移區形成體二極體；寄生BJT、接觸與封裝也可能影響瞬態。邏輯NMOS的四端圖是起點，不能完整替代功率結構。

$$
P_{cond}\approx I_{rms}^2R_{DS(on)},\qquad
E_{gate}\sim Q_GV_{drive}.
$$

第一式需使用相應閘壓與接面溫度的導通電阻；第二式為閘驅供能量尺度，實際分配依驅動與回收方式。閘電荷與Miller平台受偏壓和測試電流影響，不能用一個固定輸入電容概括所有切換。

## IGBT的導電調變

IGBT結合閘控制與雙極注入，少數載子提高漂移區導電率，降低某些高耐壓條件的導通代價；關斷時儲存載子可形成尾電流。MOSFET和IGBT的優劣取決於電壓、頻率、電流和熱條件，不是誰在所有情況都更先進。

例如10A均方根、指定條件$20\,\mathrm{m\Omega}$，導通損失約2W；升溫後電阻若變30毫歐，就成3W。若還有切換、二極體與驅動損耗，不能把2W當整個系統總損失。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/44.svg" target="_blank" rel="noopener" aria-label="放大功率MOS、IGBT與GaN通道"><img src="assets/figures/44.svg" alt="三欄區分多數載子MOS、雙極注入IGBT與異質結構GaN通道，不能只靠能隙排名。" loading="lazy"></a><figcaption>結構與材料是不同分類維度；寬能隙不等於所有指標都更好。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「功率MOSFET、體二極體與IGBT」：逐欄指出導通載子、儲存與關斷限制。接著回答：同一電流把Ron減半，就能保證總損失減半嗎？</p></div>

**練習：**同一電流把Ron減半，就能保證總損失減半嗎？

<details><summary>展開解析</summary>

不能；只有該導通損失分量減半，切換、電荷、二極體、驅動與其他損失仍需另外計入。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py power`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://www.ti.com/document-viewer/lit/html/SSZTCR5)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
