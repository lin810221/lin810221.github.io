# 從零執行選讀工具：環境、輸出與重現

核心不需安裝任何套件，隔離環境和輸出目錄讓結果可追溯。

## 安裝與最短路線

網頁閱讀不需要Python。若要重現計算，安裝查核日正式Python3.15.2，解壓程式包後進入 `examples`。Windows可依序執行：

```powershell
py -3.15 -m venv .venv
.venv\Scripts\python.exe run_lab.py --list
.venv\Scripts\python.exe lab02.py
.venv\Scripts\python.exe test_examples.py
.venv\Scripts\python.exe project.py --output report-first
```

macOS／Linux使用 `python3.15 -m venv .venv` 與 `.venv/bin/python`。全部核心僅使用標準函式庫，沒有API key、雲端服務或額外pip需求。

## 輸出與不覆寫

專題要求新的輸出目錄；目錄已存在就報錯，避免不知不覺覆蓋上一次結果。若要重跑，換一個清楚命名的新目錄，再比較摘要與CSV。結果的參數和模型說明要與檔案一起保留，不只保存一張截圖。

## 雜湊驗證

檔案完整性以SHA256記錄，概念是

$$h_k=\operatorname{SHA256}(\mathrm{bytes}_k).$$

相同雜湊用來確認位元組沒有改變，不證明物理模型或數值答案正確。數值正確性由測試、守恆與獨立解析比較提供。

## 測試內容

51項核心測試包含維度、非有限數、奇異網路、四受控源、隨機電阻網路守恆、二階方程殘差、峰值／RMS、互感被動界限與下載後匯出。命令成功代表這些軟體條件已驗證，沒有涵蓋硬體或所有可能電路。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大從零執行選讀工具：環境、輸出與重現圖解"><img src="assets/figures/46.svg" alt="5V來源、1k串聯、10k負載與1μF並聯，DC輸出4.545V，τ0.909ms。" loading="lazy"></a><figcaption>CircuitBench：真正的負載RC專題。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「從零執行選讀工具：環境、輸出與重現」讀圖：用同一拓撲比較DC、AC與暫態，核對負載造成的兩種改變。接著回答：為何專題不允許直接覆寫既有報告目錄？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**為何專題不允許直接覆寫既有報告目錄？

<details><summary>展開解析</summary>

保留每次參數、資料和驗證證據；重跑使用新目錄，避免前後結果混雜或遺失。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab24.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab24.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/lecture-notes/)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
