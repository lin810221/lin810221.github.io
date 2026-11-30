# 實際執行、守恆與網格收斂

一次成功輸出還不夠；把同一模型放到多個網格並比較。

## 重現命令

完整解壓`examples.zip`，進入`examples`，使用Python3.15.2：

```sh
python test_examples.py
python run_models.py pn
python devicebench.py --output reports/first
```

輸出目錄必須尚不存在，避免覆蓋證據。Windows可用`py -3.15`或虛擬環境的完整python路徑；macOS與Linux可用`python3.15`。只用標準函式庫，不需GPU、API key或pip套件。

## 三個互相獨立的檢查

$$
\epsilon_s(E_R-E_L)=\sum_{i=1}^{N-2}\rho_i h,\qquad
np=n_i^2,\qquad
e_h=\max_i|\psi_h(x_i)-\psi_{ref}(x_i)|.
$$

Gauss式使用內部節點控制體與邊電場，兩者範圍需一致。257、513、1025節點對2049節點參考比較，網格變細時最大電位差應下降。參考仍是有限網格，所以不是精確真解。

47項測試包含守恆、解析極限、符號、穩定少數濃度、MOS電荷與失敗回報。原始摘要保存實際結果，重播曲線與CSV對應；這些支持指定模型數值正確，不宣稱真實製程已驗證。若更改參數或程式，應重新產生報告並核對來源雜湊。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/54.svg" target="_blank" rel="noopener" aria-label="放大網格收斂：接近更細參考解"><img src="assets/figures/54.svg" alt="三個網格的電位最大差異，參考為2049節點，誤差隨網格細化下降。" loading="lazy"></a><figcaption>同一模型、同一區域與邊界；實際CSV可重新計算。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「實際執行、守恆與網格收斂」：讀出參考解的有限性；說明本圖證明數值收斂而非真實元件精度。接著回答：網格收斂且載子乘積符合平衡，就能證明實際二極體正偏電流正確嗎？</p></div>

**練習：**網格收斂且載子乘積符合平衡，就能證明實際二極體正偏電流正確嗎？

<details><summary>展開解析</summary>

不能。本專題沒有解偏壓電流；驗證只覆蓋明列平衡Poisson模型與離散求解。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.python.org/downloads/release/python-3152/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
