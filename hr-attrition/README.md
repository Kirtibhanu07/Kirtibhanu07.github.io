# Employee attrition | Kirti Bhanu

[Explore the dashboard](https://kirtibhanu07.github.io/hr-attrition/) · [SQL exercises](analysis.sql) · [IBM fictional employee data on Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)

## Where should HR investigate first?

Of 1,470 records, 237 show an exit (16.12%). Employees reporting overtime had a 30.53% exit share versus 10.44% for those without overtime. The gap also appears in each department. In Sales, 48 of 128 employees reporting overtime left, compared with 44 of 318 without overtime.

Start with a review of scheduling and workload in Sales. Compare similar roles and tenure groups before attributing the gap to overtime. The dataset has no exit dates, reporting period or income currency. The percentages describe this sample and cannot establish causation.

## Reproduce the analysis

1. Import the source CSV into Excel. Confirm 1,470 distinct EmployeeNumber values and check for missing values.
2. Add ExitFlag with `=IF(B2="Yes",1,0)` and RetainedFlag with `=1-AM2` using the corresponding cell reference. Group monthly income at 3,000, 6,000 and 10,000. Group tenure at 1, 3 and 6 years and age at 25, 35 and 45 years.
3. Compare Department and OverTime in a PivotTable. Count employee IDs, sum the flags for counts and average ExitFlag for exit share.
4. Run analysis.sql against the original CSV imported into SQLite as employees. The final four queries return percentages on a 0–100 scale.
5. In Google Data Studio, use record count, summed flags and average ExitFlag formatted as a percentage. Break down the average by JobRole, Department, PayBand and OverTime.

The public HTML dashboard uses aggregate counts from the Excel analysis. The Google Data Studio report is separate. No individual records are included in this folder.
