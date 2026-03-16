# Predict Customer Churn

- Project **Predict Customer Churn** of ML DevOps Engineer Nanodegree Udacity

## Project Description
This project implements a machine learning pipeline to predict customer churn for a bank using clean code principles and best practices. The project transforms a Jupyter notebook into a production-ready Python library with proper error handling, logging, and testing.

The solution includes:
- Exploratory Data Analysis (EDA)
- Feature Engineering with categorical encoding
- Model Training using Random Forest and Logistic Regression
- Model Evaluation with classification reports and ROC curves
- Feature Importance Analysis
- Model Persistence

## Files and data description

### Project Structure
```
.
├── churn_library.py          # Main library with all functions
├── churn_script_logging_and_tests.py  # Testing and logging script
├── churn_notebook.ipynb      # Original Jupyter notebook
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── environment.yml           # Conda environment configuration
├── environments_no_builds.yml # Portable conda environment
├── data/
│   └── bank_data.csv        # Customer churn dataset
├── images/
│   ├── eda/                 # Exploratory data analysis plots
│   │   ├── churn_histogram.png
│   │   ├── customer_age_histogram.png
│   │   ├── marital_status_histogram.png
│   │   ├── total_trans_ct_histogram.png
│   │   └── heatmap.png
│   └── results/             # Model evaluation results
│       ├── rf_classification_report.png
│       ├── lr_classification_report.png
│       ├── roc_curve_comparison.png
│       └── feature_importance_plot.png
├── models/
│   ├── rfc_model.pkl        # Trained Random Forest model
│   └── logistic_model.pkl   # Trained Logistic Regression model
└── logs/
    └── churn_library.log    # Execution logs
```

### Key Files
- **churn_library.py**: Core library containing all functions for data processing, model training, and evaluation
- **churn_script_logging_and_tests.py**: Testing suite with pytest fixtures and logging
- **churn_notebook.ipynb**: Original exploratory notebook
- **data/bank_data.csv**: Dataset with customer features and churn labels


## Running Files

### 1. Train Models and Generate Reports
Run the complete pipeline:
```bash
python churn_library.py
```

This will:
- Import and process the data
- Perform exploratory data analysis
- Engineer features with categorical encoding
- Train Random Forest and Logistic Regression models
- Generate classification reports and ROC curves
- Save trained models to `./models/`
- Save visualizations to `./images/`

### 2. Run Tests
Execute the test suite:
```bash
pytest churn_script_logging_and_tests.py -v
```

Or run with coverage:
```bash
pytest churn_script_logging_and_tests.py -v --cov=churn_library --cov-report=html
```

### Expected Output
When you run the files successfully, you should see:
- EDA plots saved in `./images/eda/`
- Model evaluation plots in `./images/results/`
- Trained models in `./models/`
- Execution logs in `./logs/churn_library.log`
- Test results in terminal with pass/fail status

## Author
Shaady Khatab

## License
This project is part of the Udacity ML DevOps Engineer Nanodegree program.

## Acknowledgments
- Udacity for the project template and guidance
- Dataset provided by Kaggle/Udacity