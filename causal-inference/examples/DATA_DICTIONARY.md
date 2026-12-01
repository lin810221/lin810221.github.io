# CausalBench資料字典

全部為原創合成數據或完整機率法則，沒有真實個人資料與政策效果。CSV採UTF-8，第一列為欄名，空白欄表示未報或不適用，不當成零。

| 檔案 | 列數 | 欄位與解釋 |
| --- | --- | --- |
| cohort.csv | 4800 | source區分observational與randomized，id在各來源內唯一；x、w為二元基線；a為接受；y為觀察連續結果；oracle_y0、oracle_y1、oracle_tau、oracle_p只供模擬核對，不進估計器 |
| nuisance.csv | 2400 | id對應觀察資料；fold為0至3；p_hat、mu0_hat、mu1_hat是其他折的預測；aipw_score及ate_weight是該列估計貢獻與權重 |
| estimates.csv | 10 | method、estimand、estimate、oracle_population_reference、se_iid_asymptotic；只有有論證的iid近似列報SE，不混用不同目標 |
| double_robustness.csv | 4 | correct_propensity、correct_outcome、expected_aipw、oracle_ate；完整機率期望，不是有限抽樣結果 |
| did_panel.csv | 1024 | design區分parallel與differential_trend；unit、treated_group、time、post、outcome、oracle_effect；兩種設計各64個體八期，真效果均2 |
| staggered.csv | 18 | 三群六期，group、start、time、treated、outcome、oracle_effect、twfe_treated_weight、group_time_att；never的start99是明列哨值，非實際研究期 |
| rd_data.csv | 400 | running從負到正，treated由零門檻決定，outcome為兩側不同曲率與1.5跳躍的無雜訊曲線 |
| rd_bandwidth.csv | 5 | jump、left_intercept、right_intercept、left_n、right_n、bandwidth、note；局部三角核點估計，不含RBC區間 |
| iv_scenarios.csv | 6 | complier_share、direct_z_to_y、first_stage、reduced_form、wald、oracle_late、oracle_population_ate；改變complier比例及工具直接作用 |
| sensitivity.csv | 21 | strength_ua、strength_uy、bias_factor、adjusted_rr_from_2；明列強度下的RR偏差因子示範，非真實混淆調整估計 |

所有連續結果都是假設尺度，沒有薪資、醫療或其他物理單位。DGP中的效果與成本需在同一宣告尺度解讀。

`summary.json`保存環境、種子、目標、誤差、診斷與範圍，`manifest.json`保存11個輸出成員的SHA-256。清單不對自身雜湊。`cohort.csv`的id需搭配source使用，不把兩個來源的同號個體視為同一人。
