# 同步與非同步重設各有時間合約

reset不是魔法初始化指令，釋放時機和跨域策略同樣重要。

## 同步重設

同步reset只有在有效時脈邊緣被取樣。若脈衝完全落在兩個邊緣之間，就可能完全沒作用。本課範例採同步高有效reset，且它優先於enable；測試先給明確的重設邊緣，不依賴未說明的上電值。

## 非同步重設

非同步assert可不等時脈邊緣就使儲存元件進入重設狀態，但release仍須符合器件的recovery／removal等時序要求。常見架構是非同步assert、在各時脈域同步解除；具體級數、路由和器件要求需另驗證，不能把一條解除訊號直接任意分送所有不同時脈域。

## 重設哪些狀態

控制器狀態、valid、指標與計數常需要明確起點；大型資料陣列是否全部reset則有面積和資源推導成本。若用valid保證未寫資料不被使用，就應把這個合約寫進介面與測試。沒有重設資料位不必然錯，假裝它已知則可能隱藏錯誤。

## 驗收邊界

事件模擬可以驗證描述中的優先序和reset期間輸出，無法單靠零延遲RTL證明實體reset樹和解除亞穩態已安全。把功能重設測試與實體時序驗證分開紀錄，才知道還缺哪種證據。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener" aria-label="放大同步與非同步重設各有時間合約圖解"><img src="assets/figures/21.svg" alt="帶使能DFF的資料與時脈分開，重設與資料優先序由規格決定。" loading="lazy"></a><figcaption>D正反器只在有效邊緣更新。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「同步與非同步重設各有時間合約」讀圖：預測同一有效邊緣上reset、enable與D同時改變時的優先序。本節再檢查：同步reset脈衝完全落在兩個有效邊緣之間，是否一定會重設？</p></div>

**練習：**同步reset脈衝完全落在兩個有效邊緣之間，是否一定會重設？

<details><summary>展開解析</summary>

不一定，因為沒有被有效邊緣取樣。需要依時脈、脈寬與重設架構保證可觀察到。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://docs.altera.com/r/docs/683082/25.1/quartus-prime-pro-edition-user-guide/metastability-analysis-in-the-quartus-prime-software?contentId=3CBUkHSAI_WP06VDKqCqNQ)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
