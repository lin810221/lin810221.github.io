# 深度模型與時間序列基礎模型

模型規模可以擴大表達能力，評估仍需回到資料、資訊集、步長和分布。

## 從序列架構到預訓練
RNN、TCN和Transformer可學習時間依賴；patch把連續區段組成輸入單位，分位或分布輸出則需相應損失。全域訓練、zero-shot、微調和in-context適應是不同使用方式，不能用同一個基準名稱混稱。
截至查核日，作者資料已有TimesFM-3的多變量預測介紹；它是後續研究與模型方向，不表示本課已下載、執行或驗證其當日服務API。引用正式研究年份與當前作者介紹分開記錄，避免把2024原始論文當成所有版本的完整規格。
## 基礎模型仍有任務邊界
需核對context與horizon限制、頻率、缺失、外生資訊、正值或尺度、概率輸出語意，以及預訓練與測試資料可能重疊的評估問題。zero-shot不表示不需任何任務規格，也不保證每條序列更好。
本課不執行深度或基礎模型訓練，提供概念、比較設計與跨課閱讀[Transformer與LLM原理](../transformer/index.html)、[PyTorch](../pytorch/index.html)。簡單基準和固定保留測試仍是引入大型模型前的必要對照。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/54.svg" target="_blank" rel="noopener" aria-label="放大樹模型常難外推超出訓練數值範圍"><img src="assets/figures/54.svg" alt="同一原點的Ridge與forest實算12步預測。" loading="lazy"></a><figcaption>每個原點重新以過去資料訓練；數值結果不是所有資料上的模型排名。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「深度模型與時間序列基礎模型」：比較模型函數族、趨勢外推與lag遞迴；不預設必定哪個勝。再回答：zero-shot模型沒有在本地測試集訓練，是否就能略過資訊與評估設計檢查？</p></div>

**練習：**zero-shot模型沒有在本地測試集訓練，是否就能略過資訊與評估設計檢查？

<details><summary>展開解析</summary>

不能。仍需核對輸入可用性、目標與分布語意、資料重疊、步長和公平基準；zero-shot不是普遍優越保證。

</details>

## 來源與實作範圍

[原作者或官方方法資料](https://research.google/blog/timesfm-3-a-zero-shot-foundation-model-for-multivariate-forecasting/)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
