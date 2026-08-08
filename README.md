# Data Cleaning & Visualization Project

## Internship Task
**Project:** Data Cleaning & Visualization  
**Dataset:** Retail Sales (synthetic raw dataset with intentional quality issues)  
**Libraries:** Pandas, NumPy, Matplotlib, Streamlit

## Objectives
- Handle missing values
- Detect and remove duplicates
- Detect and handle outliers
- Transform and preprocess data
- Create visual reports
- Build an interactive dashboard
- Communicate business insights

## Cleaning Summary
| Check | Result |
|---|---:|
| Raw records | 1,020 |
| Clean records | 1,000 |
| Duplicate records removed | 20 |
| Missing values before | 71 |
| Missing values after | 0 |
| Total sales | ₹126,816.96 |
| Average order value | ₹126.82 |
| Top category | Clothing |
| Top region | South |

## Methods
1. Categorical missing values → mode imputation.
2. Numeric missing values → median imputation.
3. Duplicate records → exact duplicate removal.
4. Outliers → IQR-based capping.
5. Dates → converted to datetime.
6. Feature engineering → Month, Month_Num, Revenue and Discount_%.
7. Visualization → monthly trend, category, region, distribution and payment-method charts.

## Run the project
```bash
pip install -r requirements.txt
python data_cleaning_visualization.py
streamlit run dashboard.py
```

## Project Files
- `data/raw_sales_data.csv` — raw dataset
- `data/cleaned_sales_data.csv` — cleaned dataset
- `data_cleaning_visualization.py` — complete preprocessing script
- `dashboard.py` — interactive Streamlit dashboard
- `Data_Cleaning_Visualization.ipynb` — notebook
- `outputs/` — charts
- `report.html` — final report
- `requirements.txt` — dependencies

## Conclusion
The workflow converts messy raw data into a clean analytical dataset and communicates the results through visualizations and an interactive dashboard.
