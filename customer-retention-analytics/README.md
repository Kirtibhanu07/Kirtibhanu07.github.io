# Who should we win back?

[Open the interactive case study](https://kirtibhanu07.github.io/customer-retention-analytics/)

36,191 orders from 5,850 identified customers generated £16.91m in gross sales. The top fifth accounted for 77%. Among those buyers, 216 had gone over 90 days without a purchase. Their £1.57m historical spend motivates a controlled reminder test. It is not a forecast of recovered sales.

## Reproduce

Download and unzip [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) by Daqing Chen, UCI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The CSV and JavaScript summaries are derived from the original workbook. Run inside this directory with Python 3.11+.

    python3 -m pip install -r requirements.txt
    python3 extract.py /path/to/online_retail_II.xlsx
    python3 analyse.py

Open index.html. The original workbook parser expects the unmodified UCI shared-string XML layout. The sheets overlap, so switch to sheet two on 1 December 2010. Exclude partial December 2011, anonymous transactions, cancellations and nonpositive quantities or prices. Keep repeated line items within a sheet because identical lines may be legitimate. Aggregate by invoice in SQLite. Gross spend includes positive charges and excludes refunds. Customers may include wholesalers.

## Definitions

* Recency is days since last order at 1 December 2011. Frequency counts invoices. Monetary value sums observed gross purchases. Active buyers have recency ≤90 days and are grouped by 1, 2–4 or 5+ orders. Inactive buyers split at the 80th spend percentile.
* Monthly retention counts distinct buyers active in each subsequent month divided by original cohort size. Buyers can return after a gap. Cohorts have unequal follow-up. Overall repeat rate is descriptive.
* K-means uses four exploratory groups on standardized log(1+x) features. Logistic regression uses log RFM as of 1 March 2011 to predict no purchase in the following 90 days. Test at 1 September with the same horizon. Buyers can appear in both snapshots. This measures later performance on the evolving customer base.
* For Power BI import customers.csv locally as Customers and retention.csv as Retention. Unpivot M1–M23, divide values by 100 and format as percentages. Use cohort rows and month columns with conditional shading. Keep these tables separate. Measures below use the customer table.

    Buyers = COUNTROWS(Customers)
    Gross GBP = SUM(Customers[gross])
    Repeat Rate = DIVIDE(CALCULATE([Buyers], Customers[orders] > 1), [Buyers])
