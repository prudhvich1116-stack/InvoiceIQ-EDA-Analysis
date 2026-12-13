# INVOICEIQ – Business Insights and ML Hypotheses

## Project: Invoice Payment Delay \& Cash-Flow Intelligence Platform

**Internship:** Orvians Technologies – AI/ML Internship  
**Week:** 2 – Data Visualization and Exploratory Data Analysis  
**Dataset:** Global B2B Invoice \& Payments Dataset

## 1\. Dataset Overview

* Total invoice records: 2,500,000
* Total columns: 38
* Total invoice amount: 85,098,196,047.03
* Average invoice amount: 34,039.28
* Total overdue invoices: 249,714
* Supported currencies: INR, USD, EUR, GBP, AUD, CAD.

## 2\. Business Insights

### Insight 1: Invoice Amount Distribution

The average invoice amount is approximately 34,039.28, while the median is 25,432.81.

Business Interpretation:
Invoice amounts vary considerably, indicating different transaction sizes across customers and product categories.

ML Hypothesis:
Invoice amount may contribute to predicting overdue payment risk.

### Insight 2: Overdue Invoice Analysis

A total of 249,714 invoices are classified as overdue, representing approximately 10% of all invoices.

Business Interpretation:
Overdue invoices represent a significant outstanding payment category.

ML Hypothesis:
Historical invoice characteristics may help identify invoices with higher overdue risk.

### Insight 3: Currency-Wise Overdue Risk

GBP has the highest overdue percentage at approximately 10.08%, while CAD has the lowest at approximately 9.92%.

Business Interpretation:
Overdue percentages are relatively similar across currencies.

ML Hypothesis:
Currency may provide additional information when evaluating payment risk.

### Insight 4: Payment Method Analysis

Cheque has the highest overdue percentage at approximately 10.07%, while Digital Wallet has the lowest at approximately 9.86%.

Business Interpretation:
Payment methods show small differences in overdue rates.

ML Hypothesis:
Payment method could be evaluated as a potential predictive feature.

### Insight 5: Product Category Analysis

Electronics generates the highest category sales, approximately 18.52 billion in dataset currency units.

Business Interpretation:
Electronics represents a major portion of the invoice value.

ML Hypothesis:
Product category and invoice amount may help explain differences in payment behaviour.

### Insight 6: Customer Country Analysis

Australia has the highest overdue percentage at approximately 10.10%, while Germany has the lowest at approximately 9.87%.

Business Interpretation:
Overdue percentages differ slightly across customer countries.

ML Hypothesis:
Customer country may be investigated as a geographical risk feature.

### Insight 7: Yearly Invoice Trends

Invoice volumes remain relatively stable between 2019 and 2023, with approximately 500,000 invoices per year.

Business Interpretation:
The dataset provides a relatively balanced yearly invoice distribution.

ML Hypothesis:
Invoice date features may help identify temporal patterns in payment behaviour.

### Insight 8: Payment Duration

The average Days to Pay among paid invoices is approximately 15 days.

Business Interpretation:
Most paid invoices demonstrate relatively short payment durations.

ML Hypothesis:
Invoice amount, payment terms and customer characteristics could be investigated to estimate settlement time.

### Insight 9: Currency and Product Category

INR and USD represent the largest invoice populations in the dataset.

Electronics and Office Supplies contribute substantially to total invoice value.

Business Interpretation:
These categories and currencies account for considerable transaction activity.

ML Hypothesis:
Currency and product category may improve invoice segmentation and payment-risk analysis.

### Insight 10: Late Payment Data Quality

The current dataset contains no paid invoices classified as late according to the calculated payment-date versus due-date comparison.

Business Interpretation:
The current paid-invoice records do not provide positive examples of late payments.

ML Hypothesis:
Before developing a late-payment classification model, the target variable and source data must be validated with the mentor.

## 3\. Important Data Quality Observations

1. All 1,700,035 paid invoices currently have a paid\_late\_flag value of zero.
2. Non-paid invoices also contain payment dates, which require investigation.
3. Payment dates for non-paid invoices match their due dates in the observed dataset.
4. The overdue status should not automatically be interpreted as an actual payment transaction.
5. Constant target values may prevent meaningful classification model training.

## 4\. Conclusion

Week 2 involved exploratory data analysis, business insights, currency-wise analysis, overdue risk analysis and correlation analysis.

The analysis identified important invoice patterns and potential predictive features.

Further investigation of payment-date consistency and overdue labels is necessary before developing reliable machine learning models.

**Next Stage:** Invoice Aging Analysis and preparation for predictive modelling.

