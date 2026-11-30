# 交流瞬時功率與平均功率

電壓電流同時變動，平均功率還取決於相位差。

## 從相乘推平均

採RMS幅值，$v=\sqrt2V\cos\omega t$、$i=\sqrt2I\cos(\omega t-\phi)$，其中正 $\phi$ 表示電流落後。瞬時功率為

$$p(t)=VI[\cos\phi+\cos(2\omega t-\phi)],\qquad P=VI\cos\phi.$$

平均功率是整週期平均，單位瓦特。瞬時功率的振盪頻率是來源兩倍；理想儲能元件的瞬時功率可正可負，平均則零。

## 一百二十伏特例子

一百二十伏特RMS、十安培RMS、電流落後約三十六點八七度，平均功率九百六十瓦。只乘兩個有效值得到一千兩百，這是視在功率的大小，不是實際平均能量流率。

## 不同元件

純電阻電壓電流同相，瞬時功率非負；理想電感和電容相差九十度，週期內往返交換能量，平均不耗能。實體元件有損耗，總平均功率不會只由理想反應元件公式描述。

## 一般波形的限制

若有諧波或非正弦波，仍可用時間積分平均功率，但不能把整個波形的功率因數簡化成單一相位差餘弦。各次諧波、畸變與DC成分需按一致定義處理。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/34.svg" target="_blank" rel="noopener" aria-label="放大交流瞬時功率與平均功率圖解"><img src="assets/figures/34.svg" alt="120Vrms、10Arms、功率因數0.8落後，P960W、Q720var、|S|1200VA。" loading="lazy"></a><figcaption>複功率三角形。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「交流瞬時功率與平均功率」讀圖：用共軛乘法核對P與Q，不把VA直接當W。接著回答：120伏特RMS、10安培RMS，電流落後且餘弦0.8，平均功率多少？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**120伏特RMS、10安培RMS，電流落後且餘弦0.8，平均功率多少？

<details><summary>展開解析</summary>

$P=120\times10\times0.8=960\,\mathrm{W}$，視在功率1200伏安。

</details>

## 選讀：用程式驗算

核心閱讀和習題不需要Python。已設定環境時，在程式包的 `examples` 目錄執行 `python lab19.py`。先以 `python run_lab.py --list` 核對目的，再將輸出的數值、方向與本節手算對照。它是理想模型的數值驗證，不能替代元件規格或硬體量測。

<!-- example:lab19.py -->

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/15-4-power-in-an-ac-circuit)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
