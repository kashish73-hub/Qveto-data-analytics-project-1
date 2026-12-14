# Qveto Data Analytics Internship | Project 1

This repository contains our team's Project 1 submission for the Qveto Data Analytics internship. The analysis is documented in a Jupyter notebook, with a separate file for the Python dependencies.

## Repository Contents

| File | Purpose |
| --- | --- |
| [primary.ipynb](primary.ipynb) | Main Jupyter notebook for the project analysis |
| [requirements.txt](requirements.txt) | Python packages required to run the notebook |
| [8gx2fvg2k6-5.zip](8gx2fvg2k6-5.zip) | Project archive |

## View the Analysis

Open [primary.ipynb](primary.ipynb) on GitHub to review the notebook. To rerun it locally, follow the steps below.

## Run Locally

1. Clone or download this repository.
2. Open a terminal in the project folder and install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Open `primary.ipynb` in Jupyter Notebook or VS Code with the Jupyter extension.
4. If the notebook reads files from the ZIP archive, extract it and update the notebook's input paths to match the extracted files.
5. Run the notebook cells from top to bottom.

## Week 2 — Power BI Delivery Performance Dashboard

**Contributor:** Kashish

Built a Power BI report using the cleaned DataCo supply chain data from
the team's SQLite database. The report summarizes delivery and cancellation
KPIs and compares actual and scheduled shipping days by shipping mode.

### Verified KPIs

| Metric | Result | Definition |
| --- | ---: | --- |
| Total orders | 65,752 | Unique order IDs |
| Late orders | 36,048 | Orders marked `Late delivery` |
| Late delivery rate | 54.82% | Late orders ÷ total orders |
| Cancellation rate | 2.08% | 1,367 orders with `Order Status = CANCELED` ÷ total orders |

### Key findings

- **First Class** had the highest late delivery rate at **95.27%** (9,602 of 10,079 orders).
- **Standard Class** recorded the most late orders (**14,995**), with a late delivery rate of **38.13%**.

### Open the report

Download [Project1_Week2_Delivery_KPIs.pbix](Project1_Week2_Delivery_KPIs.pbix)
and open it in Power BI Desktop. Start with **Delivery Overview**, then open
**Shipping Mode Analysis** to compare actual and scheduled shipping days.

### Week 3 handoff

Jahnavi will use the same KPI definitions to compare delivery performance
across regions and identify which regions warrant further investigation.

## Team Workflow

Team members work on separate branches and open pull requests to merge their contributions into `main`. Reviewers can find the latest merged version on the `main` branch.
