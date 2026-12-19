# Dataset Analysis (`titanic3`)

Exploratory data analysis project using Python (`pandas`, `numpy`) on `data/titanic3.csv`.

## Dataset Source
- Dataset: `titanic3.csv` (`data/titanic3.csv`)
- Source link: [https://github.com/rolandmueller/titanic/blob/main/titanic3.csv](https://github.com/rolandmueller/titanic/blob/main/titanic3.csv)
- Repository link: [https://github.com/raed2005com-ai/dataset-analysis](https://github.com/raed2005com-ai/dataset-analysis)

## How to Run
```bash
uv venv
.\.venv\Scripts\Activate.ps1
uv pip install pandas numpy
python analysis.py
'''

## Findings and Limitation

Overall survival in the dataset is about 38.2%, with notable differences across passenger classes and missing values concentrated in age, fare, and body. Numerical summaries show fare is right-skewed with high outliers, while age spans from infants to 80 years. One limitation of this analysis is that age and fare have missing entries and body is mostly missing, which can bias unweighted averages if not handled carefully.
Note: pandas std() uses ddof=1 by default while numpy std() uses ddof=0.
