# 晶圓sort、bin與wafer map

晶圓測試提供的是帶座標與條件的裸晶觀察，不只是挑出一種顏色的晶粒。

## 測試與分檔是什麼

Prober讓探針與晶粒pad接觸，ATE施加條件、量測並依程式分類。硬體bin通常對應實際分選處置，軟體bin可更細地記錄失敗類型或性能等級；具體定義要看站點規則。Wafer map保留每顆晶粒座標、方向與結果，供挑晶和後續追溯。只存總pass率會失去空間型態與身份。

失敗可能來自晶粒、接觸、測試程式或測試環境。環狀、邊緣或局部群聚可提供製程線索，但也可能和接觸、溫度或map轉換有關。先驗證座標與方向沒有鏡射或旋轉錯位，再對照晶圓製程與測試履歷。

## 一顆晶粒要留下哪些欄位

至少包含晶圓與批次、晶粒座標、程式與版本、測試溫度、供電、首次bin、重測bin、site與時間。選取已測裸晶後，這個身份要一路連到組裝單位；多晶粒封裝還需記錄每個位置用了哪顆晶粒，否則後續失效無法回溯。

範例：同一site所有晶粒漏電一起偏高，先查接觸器、清潔與儀器通道；若所有site都在晶圓邊緣偏高，再查空間與製程關聯。這些是用來安排檢查順序的假說，仍需獨立證據確認。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/07.svg" target="_blank" rel="noopener" aria-label="放大晶圓map是帶座標與測試條件的資料"><img src="assets/figures/07.svg" alt="晶圓格點以不同bin示意，保留中心、方向和位置。" loading="lazy"></a><figcaption>人工示意圖非實際量測map；bin不是失效根因的唯一證明。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「晶圓sort、bin與wafer map」：選一顆晶粒，記下座標、bin、測試版本與接觸資訊。再用本節條件回答：Wafer map某角落全fail，第一步就該改製程嗎？</p></div>

**練習：**Wafer map某角落全fail，第一步就該改製程嗎？

<details><summary>展開解析</summary>

先確認座標、接觸、site和程式，再與製程資料對照；空間關聯不能直接當根因。

</details>

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.teradyne.com/test-cell-solutions/)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
