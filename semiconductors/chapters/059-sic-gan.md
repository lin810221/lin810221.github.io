# SiC、GaN與異質通道的選擇

寬能隙是材料特性；實際性能還取決於結構、介面與封裝。

## SiC與GaN不是同一種元件

SiC MOSFET常用垂直漂移區支撐高壓，SiC氧化層介面與通道散射仍需考慮。GaN HEMT常靠異質結構、極化電荷與高遷移率通道，閘結構與常關方法又有不同實作。不能把材料名稱直接當成唯一等效電路。

## 相同條件比較損耗

$$
P_{total}\approx I_{rms}^2R_{on}+f_s(E_{on}+E_{off})+P_{drive}+P_{other}.
$$

切換能量必須對應電壓、電流、閘阻、溫度和外部寄生。不同測試條件的數字不能直接排行；高開關速度也可能增加振鈴、EMI、驅動與佈局要求。

GaN的反向導通不必等同矽MOS的傳統體二極體模型；動態導通電阻、陷阱、電流崩塌與閘極可靠度需依具體結構資料。SiC也有體二極體、閘極與短路耐受等特定條件。

若教學例$E_{on}+E_{off}=50\,\mathrm{\mu J}$、頻率100kHz，該切換損失分量為5W。提高到200kHz，在能量不變的粗略假設下變10W；實際能量可能隨溫度與波形變化，必須重新核對。

本課介紹物理與比較框架，不把任意材料宣傳圖當成真實系統效率證明。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/45.svg" target="_blank" rel="noopener" aria-label="放大溫升與SOA：條件決定可用能力"><img src="assets/figures/45.svg" alt="損耗經接面到殼體再到環境的熱路徑散去，熱阻模型需與時間條件相配。" loading="lazy"></a><figcaption>不把絕對最大值組合成保證工作點；無實際SOA量測。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「SiC、GaN與異質通道的選擇」：指出穩態熱阻與暫態熱阻抗的差別，再核對脈衝寬度和初始溫度。接著回答：兩器件Eon數字較小者，是否系統一定更省電？</p></div>

**練習：**兩器件Eon數字較小者，是否系統一定更省電？

<details><summary>展開解析</summary>

不一定。需匹配測試條件並合計Eoff、導通、驅動、反向導通與寄生損失，還要檢查熱與可靠度。

</details>

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-772-compound-semiconductor-devices-spring-2003/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
