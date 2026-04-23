# Data Analytics Portfolio Projects

This workspace contains three beginner-to-intermediate data analytics projects:

1. `ecommerce_sales_dashboard`
2. `healthcare_data_analysis`
3. `ipl_cricket_analysis`

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
python ecommerce_sales_dashboard\src\analyze_ecommerce.py
python healthcare_data_analysis\src\analyze_healthcare.py
python ipl_cricket_analysis\src\analyze_ipl.py
```

Each script reads local CSV files and saves charts into that project's `outputs` folder.
