# 不在乎條件是規格授權，不是未知的代名詞

X可協助化簡，但必須能說明那些輸入為何不受輸出約束。

## 三個集合

把所有輸入分為必須為一的on-set、必須為零的off-set與允許任意輸出的dont-care集合。三者互不衝突。化簡項必須覆蓋on-set，不能覆蓋off-set；dont-care可納入，也可不納入。

$$\mathcal O\cap\mathcal D=\varnothing,\qquad \mathcal O\subseteq\mathcal C,\qquad \mathcal C\cap\mathcal Z=\varnothing.$$

這裡 $\mathcal C$ 是化簡式輸出為一的輸入集合，$\mathcal Z$ 為off-set。這些條件比只要求式子很短更重要。

## BCD例子

合法BCD數字只用四位中的零到九。若介面保證不會出現十到十五，且非法碼輸出確實未指定，可把那些列作不在乎；若需求改成非法時顯示錯誤符號，就必須重新填表與化簡。上游的保證也要有驗證責任，不能只在文件中假設永遠正確。

## 和模擬X分開

HDL中未初始化的暫存器可能為X，表示模擬不知道其值。把這種X當成設計不在乎，可能掩蓋重設遺漏或多重驅動。安全控制、狀態恢復和錯誤偵測尤其應明確定義非法情況，而非為了省閘任意刪除行為。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/10.svg" target="_blank" rel="noopener" aria-label="放大不在乎條件是規格授權，不是未知的代名詞圖解"><img src="assets/figures/10.svg" alt="橫向BC用Gray順序，X是規格允許的輸出選擇，非未知電壓。" loading="lazy"></a><figcaption>三變數卡諾圖與不在乎條件。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「不在乎條件是規格授權，不是未知的代名詞」讀圖：確認相鄰格只差一個變數，說明使用X前必須先有規格依據。本節再檢查：若非法BCD輸入必須顯示錯誤燈，還能把十到十五全部當成不在乎嗎？</p></div>

**練習：**若非法BCD輸入必須顯示錯誤燈，還能把十到十五全部當成不在乎嗎？

<details><summary>展開解析</summary>

不能。錯誤燈要求已約束這些輸入，必須將其輸出寫入真值表再化簡。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
