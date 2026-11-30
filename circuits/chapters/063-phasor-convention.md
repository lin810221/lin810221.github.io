# 相量慣例：RMS與正指數統一到底

選定慣例後，元件符號與複功率公式才不會互相衝突。

## 本課的統一定義

使用RMS相量 $V$ 和正時間指數，時域重建為

$$v(t)=\sqrt2\,\operatorname{Re}\{Ve^{j\omega t}\}.$$

因此微分對應乘上 $j\omega$。若另一份教材採負指數，虛部符號與相角定義會不同，不能混用。若教材採峰值相量，平均功率公式會多一半因子。

## 從時域到相量

峰值十伏特、相位三十度的餘弦，相量是 $10/\sqrt2\angle30^\circ\,\mathrm{V}$。若來源以正弦寫，先用 $\sin\theta=\cos(\theta-90^\circ)$ 轉成同一基準。

## 從相量回時域

若電容輸出 $0.5-j0.5\,\mathrm{V}$，RMS大小為 $1/\sqrt2\,\mathrm{V}$，相位負四十五度，時域為峰值一伏特的餘弦。把複數實部零點五直接當成正弦振幅，會漏掉虛部共同決定的幅值。

## 初始狀態另算

電容原先電壓與相量穩態在零時的值可能不同，完整響應需要自然項補初值。相量解只描述暫態消失後的受迫同頻部分；無阻尼或不穩定系統的自然部分未必消失，這時不能宣稱只剩相量穩態。

## 讀圖與推理

<figure class="tf-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大相量慣例：RMS與正指數統一到底圖解"><img src="assets/figures/32.svg" alt="Z=3+j4Ω，10Vrms電壓為零度，電流2Arms落後53.13度。" loading="lazy"></a><figcaption>複數阻抗與相量方向。依圖中參考方向與固定參數讀圖，非硬體量測。</figcaption></figure>

<div class="tf-task"><strong>讀圖任務</strong><p>「相量慣例：RMS與正指數統一到底」讀圖：分辨正頻率慣例、阻抗相角與電流落後方向。接著回答：相量零點五減零點五倍虛數伏特，時域峰值是多少？</p></div>

## 自我檢查與解析

先畫參考方向、列式並寫單位，再展開答案。

**問題：**相量零點五減零點五倍虛數伏特，時域峰值是多少？

<details><summary>展開解析</summary>

RMS大小約0.7071伏特，峰值一伏特，相位負45度；相量實部不是峰值。

</details>

## 來源與使用界線

[對應基礎教材或官方文件](https://openstax.org/books/university-physics-volume-2/pages/15-2-simple-ac-circuits)；查核日2026-11-30。本課文字、算例、SVG與程式為原創整理。MIT與OpenStax是基礎教材，不冒稱2026年新版；ngspice工具主線為正式版47，選讀Python為3.15.2。

本節使用已註明條件的理想集總模型；實體元件的寄生效應、額定值及儀表負載需另外檢查。讀圖中的節點0是計算參考，並不自動代表保護接地。
