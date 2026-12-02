# PlannerBench資料字典

所有資料為原創合成，金額為TWD；率是每期小數，除非欄位另說明。UTF-8、LF行尾，不含個資。

| 檔案 | 列數 | 重要欄位與範圍 |
| --- | --- | --- |
| households.csv | 3 | id；income等為月額，cash等為期初存量。付款額不自動定義完整貸款契約。 |
| cashflow.csv | 108 | household、scenario、month；opening加income減outflow等於closing。unfunded為當期累積負餘額幅度，不是已借到款項或可逐期加總的新債。 |
| loan.csv | 12 | 月末等額攤還；payment、interest、principal、balance。年名目12%、月率1%、本金120000。 |
| compound.csv | 31 | period為年；balance、paid、growth，含零時點。年費前5%，期末費1%。 |
| retirement.csv | 40 | 兩條同報酬不同順序路徑，各20年；先領後投資。required、withdrawn、unmet、return、balance。 |
| tax.csv | 16 | income_year、filing_year、taxable_net、bracket_tax；淨所得級距，未作其他認定。 |
| allocation.csv | 33 | weight、rho、sigma_a、sigma_b、sigma_portfolio；同期間兩資產模型，非估計參數。 |
| housing.csv | 15 | 三個房價情境各5年；home、debt、owner_cash、renter_cash、shared_budget及兩方淨財富。同初始資金及年度預算，未含個別台灣稅制。 |
| goals.csv | 3 | 同目標及期限、不同月報酬；required_monthly為每月末需要投入。 |
| deposits.csv | 2 | 同一人每機構合計；eligible、covered、above_limit要求已確認受保障性質。 |
| summary.json | 1份 | 版本、假設、情境摘要與LF正規化來源雜湊。 |
| manifest.json | 1份 | 其他11個輸出檔的原始SHA-256，不包含自身。 |

負現金不會被自動補零；退休資產可用額不低於零，未滿足需求另列。兩種處理回答不同問題，不可互相偷換。所有率及費用均為明示教學假設，非市場報價。
