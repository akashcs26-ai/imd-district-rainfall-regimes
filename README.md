# Project 05: All-India District Daily Rainfall Variability & Climatic Regime Classifier

[![Course](https://img.shields.io/badge/Course-Programming%20in%20Python-blue.svg)](https://duk.ac.in)
[![Python](https://img.shields.io/badge/Python-3.11%2B-brightgreen.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 1. Project Overview & Domain Context

### Project Description

**Project 05: All-India District Daily Rainfall Variability & Climatic Regime Classifier**

This project analyses district-wise daily rainfall data across India using Python. It focuses on identifying rainfall distribution patterns, extreme rainfall events, extended dry spells, seasonal variations and climatic regimes.

The project uses daily precipitation measurements to calculate rainfall statistics and classify districts according to their climatic characteristics.

### Project Information

- **Institution:** Digital University Kerala
- **Course:** M4010104 / M4020104 – Programming in Python
- **Instructor:** Dr. Sunil TT
- **Dataset:** [IMD District-Wise Rainfall Dataset – Kaggle](https://www.kaggle.com/datasets/ankitgaikar1995/imd-rainfall-dataset-2022)
- **Programming Language:** Python
- **Libraries:** NumPy, Pandas, Matplotlib, Seaborn and Plotly

### Project Objectives

- Clean and validate daily rainfall observations.
- Remove invalid calendar-day entries.
- Calculate monthly and seasonal rainfall statistics.
- Identify heavy rainfall events and extended dry spells.
- Analyse rainfall variability across Indian districts.
- Classify districts into climatic regimes.
- Generate static and interactive rainfall visualizations.

## 2. System Architecture & Pipeline Design

The application follows a modular architecture. Each module performs a separate responsibility, and the main pipeline coordinates the complete execution.

### Project Architecture

```text
Raw IMD Rainfall Dataset
          |
          v
   run_pipeline.py
          |
          v
    ingestion.py
          |
          |-- Read raw CSV
          |-- Validate calendar days
          |-- Check rainfall values
          |-- Generate clean CSV
          |-- Generate audit log
          |
          v
     analyzer.py
          |
          |-- Load cleaned dataset
          |-- Calculate rainfall metrics
          |-- Perform NumPy analysis
          |-- Perform Pandas analysis
          |-- Classify climatic regimes
          |
          v
    visualizer.py
          |
          |-- Matplotlib visualizations
          |-- Seaborn visualizations
          |-- Plotly dashboard
          |
          v
      Final Outputs
          |
          |-- Processed CSV files
          |-- Audit log
          |-- Static figures
          |-- Interactive HTML dashboard
```

### Module Description

| Module | Responsibility |
|---|---|
| `run_pipeline.py` | Main application entry point and pipeline execution |
| `src/ingestion.py` | Reads, validates and cleans rainfall data |
| `src/analyzer.py` | Performs rainfall calculations and climatic classification |
| `src/visualizer.py` | Generates static and interactive visualizations |
| `notebooks/development_cycle.ipynb` | Records exploratory analysis, experiments and testing |

### Data Flow

1. The raw IMD dataset is supplied to the ingestion module.
2. Invalid calendar days and rainfall values are validated.
3. Cleaned records and validation findings are exported.
4. The analyzer processes the cleaned data and calculates rainfall metrics.
5. Districts are classified into climatic regimes.
6. The visualizer generates figures and the interactive dashboard.

## 3. Installation & Environment Setup

### Prerequisites

- Python 3.11 or later
- Git
- Visual Studio Code or another Python IDE

### Clone the Repository

```bash
git clone https://github.com/<your-team>/imd-district-rainfall-regimes.git

cd imd-district-rainfall-regimes
```

### Create a Virtual Environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Main Dependencies

- NumPy
- Pandas
- Matplotlib
- Seaborn
- Plotly

## 4. Execution Instructions

### A. Running the Standalone Application

The complete application can be executed from the terminal using the main pipeline script.

```bash
python run_pipeline.py --input data/raw/imd_rainfall_districts_raw.csv --output-dir data/processed --report-dir reports
```

The pipeline accepts three command-line arguments:

| Argument | Description |
|---|---|
| `--input` | Path to the raw rainfall dataset |
| `--output-dir` | Directory for processed datasets and audit files |
| `--report-dir` | Directory for generated reports and visualizations |

### B. Running the Development Notebook

Launch Jupyter Notebook:

```bash
jupyter notebook notebooks/development_cycle.ipynb
```

The notebook records the development process, including data exploration, mathematical calculations, testing and visualization experiments.

### Expected Output Structure

```text
imd-district-rainfall-regimes/
│
├── README.md
├── requirements.txt
├── run_pipeline.py
│
├── data/
│   ├── raw/
│   │   └── imd_rainfall_districts_raw.csv
│   │
│   └── processed/
│       ├── clean_imd_rainfall_districts.csv
│       └── imd_ingestion_audit.log
│
├── src/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── analyzer.py
│   └── visualizer.py
│
├── notebooks/
│   └── development_cycle.ipynb
│
└── reports/
    ├── figures/
    │   ├── primary_envelope.png
    │   ├── correlation_heatmap.png
    │   └── distribution_regimes.png
    │
    ├── interactive_dashboard.html
    └── Project Report.pdf
```

## 5. Key Analytical & Statistical Findings (Q1–Q12 Summary)

The project addresses twelve engineering and analytical questions using Python programming, numerical computation, data manipulation and visualization.

| Question | Analysis | Implementation / Findings |
|---|---|---|
| Q1 | Calendar boundary and negative rainfall audit | [Add validation rules and results] |
| Q2 | Cleaned data export and audit log | [Add retained records and validation findings] |
| Q3 | Climate Regime Classifier using OOP | [Add class methods and threshold validation results] |
| Q4 | Vectorized daily rainfall statistics using NumPy | [Add monthly totals and rainy-day verification results] |
| Q5 | Heavy rainfall and extended dry-spell analysis | [Add heavy-rain-day and dry-spell findings] |
| Q6 | Ordinary Least Squares regression | [Add regression coefficients, R² and residual variance] |
| Q7 | State-wise missing observation analysis | [Add missing-value and imputation comparison] |
| Q8 | Climatic regime classification and pivot table | [Add state-wise regime distribution] |
| Q9 | Wide-to-long transformation using Pandas | [Add five heaviest rainfall events] |
| Q10 | Matplotlib Pareto chart | [Add top 20 district findings] |
| Q11 | Seaborn boxplots and heatmap | [Add state-wise and seasonal observations] |
| Q12 | Interactive Plotly dashboard | [Describe implemented dashboard features] |

### Important Rainfall Metrics

The project uses the following rainfall definitions:

- **Rainy Day:** Daily rainfall greater than or equal to 2.5 mm.
- **Heavy Rain Day:** Daily rainfall greater than or equal to 64.5 mm.
- **Extended Dry Spell:** More than 20 consecutive dry days.

### Climatic Regime Classification

The project specification identifies four climatic regimes:

| Regime | Annual Rainfall |
|---|---|
| Arid | Below 500 mm |
| Semi-Arid | 500–1000 mm |
| Sub-Humid | 1000–2000 mm |
| Humid | 2000–3000 mm |

**Add the final classification methodology and thresholds used in the actual implementation after verifying them against the approved project requirements.**

### Dataset Validation Results

- Total clean records: [Enter verified count]
- Total validation findings: [Enter verified count]
- Invalid calendar-day entries: [Enter verified count]
- Invalid rainfall entries: [Enter verified count]
- Corrupted records: [Enter verified count]

## 6. Standalone Interactive Visualizations

The project generates static figures and an interactive Plotly dashboard to explore district-level rainfall characteristics.

### Static Visualizations

The following visualizations are generated:

1. **Primary Envelope Plot:** Displays rainfall trends and the relevant statistical relationship.
2. **Correlation Heatmap:** Shows relationships between numerical rainfall features.
3. **Distribution Regimes:** Compares rainfall distributions across climatic categories.

Additional visualizations include:

- Pareto chart of the top 20 districts by heavy-rain days.
- State-level monthly rainfall boxplots.
- Month-by-state median rainfall heatmap.

### Interactive Dashboard

The interactive Plotly dashboard is generated at:

`reports/interactive_dashboard.html`

Dashboard features to document after verification:

- State-wise rainfall exploration.
- District-level exploration.
- Climatic regime visualization.
- Interactive hover information.
- District search.
- Time slider.

**Offline verification:** Confirm that the generated HTML contains the required Plotly JavaScript locally and works without an internet connection before describing it as fully offline.

## 7. Contributor Git Commit & Pull Request Log Table

The project uses Git and GitHub for source-code management and collaborative development.

Development is organized using feature branches. Contributors make small, individual commits and integrate their work through pull requests and peer review.

### Contributor Details

| Contributor Name | GitHub Handle | Assigned Module / Tasks | Verified Commit Hash Range | Merged Pull Request |
|---|---|---|---|---|
| [Name] | [GitHub handle] | [Module / task] | [Commit hashes] | [PR link] |
| [Name] | [GitHub handle] | [Module / task] | [Commit hashes] | [PR link] |
| [Name] | [GitHub handle] | [Module / task] | [Commit hashes] | [PR link] |

### Branching Strategy

Example feature branches:

```text
main
 ├── feature/ingestion
 ├── feature/analysis
 └── feature/visualization
```

### Version Control Practices

- Maintain separate feature branches for individual modules.
- Use small and meaningful commits.
- Review code before merging pull requests.
- Maintain the actual contribution history of each team member.
- Keep the main branch protected according to the project requirements.

---

**Project:** All-India District Daily Rainfall Variability & Climatic Regime Classifier  
**Course:** Programming in Python  
**Institution:** Digital University Kerala  
**Instructor:** Dr. Sunil TT
