# AdventureWorks sales and profitability

[Interactive dashboard](https://kirtibhanu07.github.io/adventureworks/) · [Excel workbook](AdventureWorks.xlsx) · [SQL](Sales.sql)

## Why did reseller sales deliver so little gross profit?

From July 2017 through 15 June 2020, 121,253 order lines generated 109.81 million in revenue and 12.55 million in gross profit. Gross margin was 11.43%, calculated as total gross profit divided by total revenue.

| Channel | Revenue | Gross profit | Margin |
|---|---:|---:|---:|
| Internet | 29,358,677 | 12,080,884 | 41.15% |
| Reseller | 80,450,597 | 470,483 | 0.58% |

Reseller bikes lost 990,700 on sales of 66.30 million. Other reseller categories generated 1.46 million of gross profit, largely from components. Compare bike models across channels and review unit costs and reseller terms before changing prices.

On 3,282 reseller lines the extended amount exceeded sales by more than 0.01. The total gap was 527,508. The discount percentage field was zero throughout, so the gap cannot be attributed to discounts without further evidence.

## Reproduce the analysis

1. Download [Microsoft’s AdventureWorks Sales workbook](https://github.com/microsoft/powerbi-desktop-samples/blob/main/AdventureWorks%20Sales%20Sample/AdventureWorks%20Sales.xlsx) as source.xlsx beside prepare.py.
2. With Python and openpyxl installed, run `python3 prepare.py`. It joins orders, territories and products to sales and generates Sales.csv and summary.json.
3. Import Sales.csv into SQLite as sales_data and run Sales.sql one statement at a time. Compare totals with the Excel Overview tab.
4. Inspect monthly changes in Excel. June 2020 is partial and 2017 begins in July. The public HTML uses monthly aggregates by category and channel. Excel contains summary data and formulas, not the source transactions.
