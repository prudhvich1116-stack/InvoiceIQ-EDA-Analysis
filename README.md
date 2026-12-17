# InvoiceIQ – Exploratory Data Analysis (Week 2)

## Invoice Payment Delay & Cash-Flow Intelligence Platform

An Exploratory Data Analysis (EDA) project focused on analyzing global B2B invoice records to understand payment patterns, identify overdue invoices, evaluate customer payment behaviour, and generate meaningful business insights.

### Internship Details
- **Organization:** Orvians Technologies
- **Program:** AI/ML Internship
- **Week:** 2 – Data Visualization and Exploratory Data Analysis
- **Project:** InvoiceIQ

### Project Overview

InvoiceIQ analyzes large-scale B2B invoice data to identify patterns in invoice payments, overdue risks, customer behaviour, payment methods, and cash-flow trends.

The project uses Python-based data analysis and visualization techniques to transform raw invoice information into meaningful business insights.

### Dataset Information

- Training Dataset: 2,500,000 records
- Testing Dataset: 2,000,000 records
- Training Features: 38 columns
- Testing Features: 34 columns

*Note: Processed datasets are excluded from this GitHub repository because of their large file sizes.*

### Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Jupyter Notebook
- Git & GitHub

### Project Structure

```text
Week-2/
│
├── Week2_EDA_Analysis.ipynb
├── Week2_EDA_Final_Report.pdf
├── Week2_EDA_Report.pdf
├── eda_analysis.py
├── bivariate_analysis.py
├── business_insights.py
├── currency_analysis.py
├── customer_analysis.py
├── invoice_aging_analysis.py
├── overdue_risk_analysis.py
├── overview_metrics.py
├── time_analysis.py
├── generate_eda_report.py
├── insights_and_hypotheses.md
│
├── bivariate_analysis/
├── business_insights/
├── currency_analysis/
├── customer_analysis/
├── invoice_aging/
├── overdue_risk/
├── overview_metrics/
└── time_analysis/
```

### Analysis Performed

**1. Exploratory Data Analysis**
- Dataset structure and dimensions
- Data types and statistical summaries
- Missing value analysis
- Payment status distribution

**2. Univariate Analysis**
- Invoice amount distribution
- Days-to-pay distribution
- Payment behaviour analysis

**3. Bivariate Analysis**
- Invoice amount vs payment status
- Payment terms vs payment status
- Relationships between invoice attributes

**4. Customer Analysis**
- Top customer identification
- Repeat customer analysis
- Customer payment behaviour
- Overdue customer analysis

**5. Invoice Aging Analysis**
- Invoice aging categories
- Outstanding invoice amounts
- Unpaid invoice analysis

**6. Overdue Risk Analysis**
- Country-wise overdue risk
- Currency-wise overdue risk
- Category-wise overdue risk
- Payment method risk analysis

**7. Currency Analysis**
- Invoice distribution by currency
- Category sales by currency
- Overdue amount analysis

**8. Time-Series Analysis**
- Monthly invoice volume
- Monthly overdue rates
- Month-end and quarter-end analysis

**9. Business Insights**
- Payment status analysis
- Product category sales
- Customer city analysis
- Yearly invoice trends

### Generated Outputs

The project generates:
- Statistical analysis reports
- CSV-based analytical summaries
- Data visualization charts
- Correlation heatmaps
- Customer and overdue risk reports
- PDF-based EDA documentation

### How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/prudhvich1116-stack/InvoiceIQ-EDA-Analysis.git
```

2. Navigate to the project directory:

```bash
cd InvoiceIQ-EDA-Analysis
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment (Windows):

```powershell
.venv\Scripts\Activate.ps1
```

5. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn plotly jupyter reportlab
```

6. Place the required processed datasets in the project directory.

7. Open the Jupyter Notebook:

```bash
jupyter notebook Week2_EDA_Analysis.ipynb
```

### Project Outcome

Successfully developed a comprehensive EDA workflow for large-scale invoice data, producing multiple visualizations, analytical summaries, customer insights, invoice aging reports, and overdue risk assessments.

The analysis provides a foundation for further machine learning development and invoice payment delay prediction.

### Author

**Prudhvi Chalapareddy**

- GitHub: https://github.com/prudhvich1116-stack
- Project Repository: https://github.com/prudhvich1116-stack/InvoiceIQ-EDA-Analysis

---

*Developed as part of the Orvians Technologies AI/ML Internship – Week 2.*
