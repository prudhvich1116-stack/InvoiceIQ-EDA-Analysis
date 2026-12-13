import os
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    PageBreak
)

OUTPUT = "Week2_EDA_Final_Report.pdf"

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=40,
    leftMargin=40,
    topMargin=40,
    bottomMargin=40
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="ReportTitle",
    parent=styles["Title"],
    fontSize=23,
    leading=30,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=20
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading1"],
    fontSize=16,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=12,
    spaceAfter=10
))

styles.add(ParagraphStyle(
    name="BodyCustom",
    parent=styles["BodyText"],
    fontSize=9,
    leading=13,
    spaceAfter=7
))

story = []

def heading(text):
    story.append(Paragraph(text, styles["SectionHeading"]))

def paragraph(text):
    story.append(Paragraph(text, styles["BodyCustom"]))

def add_chart(path, width=6.0):
    if os.path.exists(path):
        img = Image(path)
        img.drawWidth = width * inch
        img.drawHeight = width * inch * 0.55
        story.append(img)
        story.append(Spacer(1, 10))
    else:
        paragraph("Chart unavailable: " + path)

def add_table(data):
    table = Table(data, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("PADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))
    story.append(table)
    story.append(Spacer(1, 12))


# ==================================================
# PAGE 1 - INTRODUCTION
# ==================================================

story.append(Spacer(1, 80))

story.append(Paragraph(
    "INVOICEIQ",
    styles["ReportTitle"]
))

story.append(Paragraph(
    "Invoice Payment Delay & Cash-Flow Intelligence Platform",
    styles["Heading2"]
))

story.append(Spacer(1, 25))

paragraph(
    "<b>Internship:</b> Orvians Technologies – AI/ML Internship"
)

paragraph(
    "<b>Week:</b> Week 2 – Data Visualization and Exploratory Data Analysis"
)

paragraph(
    "<b>Dataset:</b> Global B2B Invoice and Payments Dataset"
)

heading("Project Objective")

paragraph(
    "The objective of this analysis is to understand invoice payment "
    "patterns, identify overdue risks, examine customer behaviour and "
    "discover business insights using statistical analysis and visualizations."
)

heading("Dataset Overview")

add_table([
    ["Metric", "Value"],
    ["Total invoice records", "2,500,000"],
    ["Total columns", "38"],
    ["Total invoice amount", "85,098,196,047.03"],
    ["Average invoice amount", "34,039.28"],
    ["Overdue invoices", "249,714"],
    ["Supported currencies", "6"]
])

heading("Analysis Modules")

paragraph(
    "Univariate analysis, bivariate analysis, currency analysis, "
    "customer analysis, invoice aging, overdue risk, correlation "
    "analysis, time-series analysis and dashboard overview metrics."
)

story.append(PageBreak())


# ==================================================
# PAGE 2 - PAYMENT ANALYSIS
# ==================================================

heading("1. Invoice and Payment Behaviour")

paragraph(
    "The dataset contains 2.5 million invoices across four payment "
    "statuses. Paid invoices represent the largest category."
)

add_table([
    ["Payment Status", "Invoice Count"],
    ["Paid", "1,700,035"],
    ["Pending", "425,590"],
    ["Overdue", "249,714"],
    ["Cancelled", "124,661"]
])

add_chart("payment_status_distribution.png")

heading("Invoice Amount Analysis")

paragraph(
    "The average invoice amount is approximately 34,039.28, "
    "while the median is approximately 25,432.81. "
    "This indicates variation in transaction sizes."
)

add_chart("business_insights/invoice_amount_distribution.png")

heading("Payment Duration")

paragraph(
    "The average Days to Pay among paid invoices is approximately "
    "15 days. Payment duration and invoice amount may be useful "
    "variables for further payment behaviour analysis."
)

add_chart("days_to_pay_distribution.png")

story.append(PageBreak())


# ==================================================
# PAGE 3 - CUSTOMER AND CURRENCY
# ==================================================

heading("2. Customer Analysis")

paragraph(
    "Customer analysis identifies high-value customers, customers "
    "with higher overdue invoice counts and repeat-customer behaviour."
)

add_chart("customer_analysis/top_customers.png")
add_chart("customer_analysis/top_overdue_customers.png")

paragraph(
    "The analysis identified 60,000 unique customers. All 60,000 "
    "customers have repeat invoices in this dataset."
)

heading("3. Currency Analysis")

paragraph(
    "Six currencies are represented: INR, USD, EUR, GBP, AUD and CAD. "
    "GBP recorded the highest overdue percentage at approximately "
    "10.08%, while CAD recorded the lowest at approximately 9.92%."
)

add_chart("currency_analysis/invoice_distribution_by_currency.png")
add_chart("currency_analysis/overdue_amount_by_currency.png")

story.append(PageBreak())


# ==================================================
# PAGE 4 - OVERDUE AND AGING
# ==================================================

heading("4. Overdue Risk Analysis")

paragraph(
    "A total of 249,714 invoices are classified as overdue, "
    "representing approximately 10% of all invoices."
)

add_chart("overdue_risk/currency_overdue_risk.png")
add_chart("overdue_risk/country_overdue_risk.png")

heading("5. Invoice Aging Analysis")

paragraph(
    "Invoice aging groups unpaid invoices into four categories "
    "based on days past due. The analysis uses 1 March 2024 "
    "as its fixed reporting date."
)

add_table([
    ["Aging Category", "Invoice Count"],
    ["0–30 Days", "1,954"],
    ["31–60 Days", "9,313"],
    ["61–90 Days", "11,135"],
    ["90+ Days", "652,902"]
])

paragraph(
    "<b>Total unpaid invoices:</b> 675,304<br/>"
    "<b>Total outstanding amount:</b> 22,985,355,001.75"
)

add_chart("invoice_aging/invoice_count_by_aging.png")

story.append(PageBreak())


# ==================================================
# PAGE 5 - TIME SERIES AND OVERVIEW
# ==================================================

heading("6. Time-Series Analysis")

paragraph(
    "Monthly invoice volumes and overdue percentages were examined "
    "to understand temporal patterns. Additional analysis evaluated "
    "month-end and quarter-end effects."
)

add_chart("time_analysis/monthly_invoice_volume.png")
add_chart("time_analysis/monthly_overdue_rate.png")

heading("7. Dashboard Overview Metrics")

add_table([
    ["Metric", "Value"],
    ["Total Invoices", "2,500,000"],
    ["Total Invoice Amount", "85,098,196,047.03"],
    ["Outstanding Invoices", "675,304"],
    ["Outstanding Amount", "22,985,355,001.75"],
    ["Past Due Invoices", "249,714"],
    ["Past Due Percentage", "9.99%"],
    ["Cancelled Invoices", "124,661"]
])

paragraph(
    "These metrics provide a foundation for an invoice monitoring "
    "dashboard and cash-flow intelligence platform."
)

story.append(PageBreak())


# ==================================================
# PAGE 6 - INSIGHTS AND ML HYPOTHESES
# ==================================================

heading("8. Business Insights and ML Hypotheses")

insights = [
    (
        "Invoice amount",
        "Transaction sizes vary considerably.",
        "Invoice amount may contribute to payment-risk prediction."
    ),
    (
        "Overdue invoices",
        "Approximately 10% of invoices are overdue.",
        "Historical invoice characteristics may help identify overdue risk."
    ),
    (
        "Currency",
        "GBP has the highest observed overdue percentage.",
        "Currency may provide additional predictive information."
    ),
    (
        "Payment method",
        "Cheque has the highest observed overdue percentage.",
        "Payment method may be evaluated as a predictive feature."
    ),
    (
        "Product category",
        "Electronics contributes substantially to invoice value.",
        "Product category may help explain payment behaviour."
    ),
    (
        "Customer country",
        "Australia has the highest observed country-level overdue percentage.",
        "Geographical features may be investigated for risk analysis."
    ),
    (
        "Yearly trends",
        "Invoice volumes remain relatively stable across years.",
        "Invoice dates may reveal temporal payment patterns."
    ),
    (
        "Payment duration",
        "Paid invoices average approximately 15 days to payment.",
        "Invoice and customer characteristics may help estimate settlement time."
    ),
    (
        "Currency and category",
        "INR and USD represent the largest invoice populations.",
        "Currency and category may improve invoice segmentation."
    ),
    (
        "Late payment validation",
        "All paid invoices currently have paid_late_flag equal to zero.",
        "The target variable must be validated before supervised model training."
    )
]

for i, (title, business, hypothesis) in enumerate(insights, 1):
    paragraph(
        f"<b>{i}. {title}</b><br/>"
        f"<b>Business interpretation:</b> {business}<br/>"
        f"<b>ML hypothesis:</b> {hypothesis}"
    )

heading("9. Important Data Quality Observations")

paragraph(
    "All 1,700,035 paid invoices have paid_late_flag equal to zero. "
    "Payment dates are also present for non-paid invoices. "
    "These observations require investigation before developing "
    "a reliable late-payment prediction model."
)

heading("Conclusion")

paragraph(
    "Week 2 established a comprehensive exploratory analysis "
    "foundation for INVOICEIQ. The analysis covered invoice "
    "distribution, payment behaviour, customer patterns, currency "
    "risk, invoice aging and time-series trends. Further validation "
    "of payment-date consistency and overdue labels is necessary "
    "before predictive modelling."
)

paragraph(
    "<b>Next Stage:</b> Data validation and preparation for "
    "predictive modelling."
)


# ==================================================
# GENERATE PDF
# ==================================================

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.drawString(40, 20, "INVOICEIQ | Orvians Technologies")
    canvas.drawRightString(
        A4[0] - 40,
        20,
        f"Page {doc.page}"
    )
    canvas.restoreState()


doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print("\n" + "=" * 55)
print("INVOICEIQ WEEK 2 PDF GENERATED SUCCESSFULLY!")
print("=" * 55)
print("File:", OUTPUT)
print("Pages: 6-page target")
print("Size:", os.path.getsize(OUTPUT), "bytes")
print("=" * 55)