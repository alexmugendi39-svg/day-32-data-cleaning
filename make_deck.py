import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.image as mpimg

def text_slide(pdf, title, body):
    fig = plt.figure(figsize=(10, 5.6))
    fig.text(0.06, 0.82, title, fontsize=24, weight="bold", wrap=True)
    fig.text(0.06, 0.62, body, fontsize=16, va="top", linespacing=1.8)
    plt.axis("off")
    pdf.savefig(fig); plt.close()

def chart_slide(pdf, title, image):
    fig = plt.figure(figsize=(10, 5.6))
    fig.text(0.06, 0.92, title, fontsize=20, weight="bold")
    ax = fig.add_axes([0.06, 0.08, 0.88, 0.78])
    ax.imshow(mpimg.imread(image)); ax.axis("off")
    pdf.savefig(fig); plt.close()

with PdfPages("output/Otieno_Findings_Deck.pdf") as pdf:
    # Slide 1 Hook
    text_slide(pdf, "10 customers are slipping away",
               "KES 1,733,000 a month at risk\nOtieno Wholesale  |  August to September 2026")
    # Slide 2 KPIs
    text_slide(pdf, "September revenue fell 33.2%",
               "August: KES 5,571,000\nSeptember: KES 3,723,500\nCustomers at risk: 10 of 29\nTop 3 share of September: 25%")
    # Slide 3 Main chart
    chart_slide(pdf, "At-risk customers by August revenue", "charts/1_at_risk_customers.png")
    # Slide 4 Supporting chart
    chart_slide(pdf, "Eldoret carries the most revenue at risk", "charts/2_risk_by_county.png")
    # Slide 5 Actions
    text_slide(pdf, "What we do this week",
               "1. Call 10 at-risk customers, largest first\n    Owner: Sales manager  |  This week\n\n"
               "2. Visit Eldoret accounts in person\n    Owner: Eldoret rep  |  Within 2 weeks\n\n"
               "3. Weekly check on declining customers\n    Owner: Director  |  This quarter")

print("Saved output/Otieno_Findings_Deck.pdf")