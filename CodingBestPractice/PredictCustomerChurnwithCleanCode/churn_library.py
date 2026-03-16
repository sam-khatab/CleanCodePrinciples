# library doc string
'''
Author: Shaady Khatab
Date: 2024-16-03
This is the churn_library module which contains all the functions for the customer
churn prediction project.
The functions include data import, EDA, feature engineering, model training, and model evaluation.
The module also contains helper functions for encoding categorical variables
and plotting feature importance.'''

# import libraries
import os
import joblib
import seaborn as sns
from sklearn.metrics import RocCurveDisplay, classification_report
from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
sns.set_theme()


def import_data(pth):
    '''
    returns dataframe for the csv found at pth

    input:
            pth: a path to the csv
    output:
            data_frame: pandas dataframe

    '''

    data_frame = pd.read_csv(pth)
    data_frame['Churn'] = data_frame['Attrition_Flag'].apply(
        lambda val: 0 if val == "Existing Customer" else 1)
    return data_frame


def perform_eda(data_frame):
    '''
    perform eda on df and save figures to images folder
    input:
            df: pandas dataframe

    output:
            None
    '''

    # Create directory if it doesn't exist
    os.makedirs('images/eda', exist_ok=True)
    # image files not getting overwritten automatically so added code to check
    # if file exists and remove it before saving new image

    quant_columns = [
        'Customer_Age',
        'Dependent_count',
        'Months_on_book',
        'Total_Relationship_Count',
        'Months_Inactive_12_mon',
        'Contacts_Count_12_mon',
        'Credit_Limit',
        'Total_Revolving_Bal',
        'Avg_Open_To_Buy',
        'Total_Amt_Chng_Q4_Q1',
        'Total_Trans_Amt',
        'Total_Trans_Ct',
        'Total_Ct_Chng_Q4_Q1',
        'Avg_Utilization_Ratio']

    plt.figure(figsize=(20, 10))
    data_frame['Churn'].hist()
    if os.path.exists('images/eda/churn_histogram.png'):
        os.remove('images/eda/churn_histogram.png')
    plt.savefig('images/eda/churn_histogram.png', dpi=100, bbox_inches='tight')
    plt.close()

    plt.figure(figsize=(20, 10))
    data_frame['Customer_Age'].hist()
    if os.path.exists('images/eda/customer_age_histogram.png'):
        os.remove('images/eda/customer_age_histogram.png')
    plt.savefig('images/eda/customer_age_histogram.png',
                dpi=100, bbox_inches='tight')
    plt.close()

    plt.figure(figsize=(20, 10))
    data_frame.Marital_Status.value_counts(normalize=True).plot(kind='bar')
    if os.path.exists('images/eda/marital_status_histogram.png'):
        os.remove('images/eda/marital_status_histogram.png')
    plt.savefig('images/eda/marital_status_histogram.png',
                dpi=100, bbox_inches='tight')
    plt.close()

    plt.figure(figsize=(20, 10))
    sns.histplot(np.array(data_frame['Total_Trans_Ct'].values),
                 stat='density', kde=True)
    if os.path.exists('images/eda/total_trans_ct_histogram.png'):
        os.remove('images/eda/total_trans_ct_histogram.png')
    plt.savefig('images/eda/total_trans_ct_histogram.png')
    plt.close()

    plt.figure(figsize=(20, 10))
    sns.heatmap(data_frame[quant_columns].corr(), annot=False,
                cmap='Dark2_r', linewidths=2)
    if os.path.exists('images/eda/heatmap.png'):
        os.remove('images/eda/heatmap.png')
    plt.savefig('images/eda/heatmap.png', dpi=100, bbox_inches='tight')
    plt.close()


def encoder_helper(data_frame, category_lst, response):
    '''
    helper function to turn each categorical column into a new column with
    propotion of churn for each category - associated with cell 15 from the notebook

    input:
            df: pandas dataframe
            category_lst: list of columns that contain categorical features
            response: string of response name [optional argument that could be used for
            naming variables or index y column]

    output:
            df: pandas dataframe with new columns for
    '''
    # gender encoded column
    for cat in category_lst:
        cat_lst = []
        cat_groups = data_frame.groupby(cat)['Churn'].mean()

        for val in data_frame[cat]:
            cat_lst.append(cat_groups.loc[val])

        data_frame[cat + '_Churn'] = cat_lst

    return data_frame


def perform_feature_engineering(data_frame, response):
    '''
    input:
              df: pandas dataframe
              response: string of response name [optional argument that could be used for naming
              variables or index y column]

    output:
              X_train: X training data
              X_test: X testing data
              y_train: y training data
              y_test: y testing data
    '''
    cat_columns = [
        'Gender',
        'Education_Level',
        'Marital_Status',
        'Income_Category',
        'Card_Category']
    data_frame = encoder_helper(data_frame, cat_columns, response=[])
    keep_cols = ['Customer_Age', 'Dependent_count', 'Months_on_book',
                 'Total_Relationship_Count', 'Months_Inactive_12_mon',
                 'Contacts_Count_12_mon', 'Credit_Limit', 'Total_Revolving_Bal',
                 'Avg_Open_To_Buy', 'Total_Amt_Chng_Q4_Q1', 'Total_Trans_Amt',
                 'Total_Trans_Ct', 'Total_Ct_Chng_Q4_Q1', 'Avg_Utilization_Ratio',
                 'Gender_Churn', 'Education_Level_Churn', 'Marital_Status_Churn',
                 'Income_Category_Churn', 'Card_Category_Churn']

    X = data_frame[keep_cols]
    y = data_frame['Churn']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42)
    return X_train, X_test, y_train, y_test


def classification_report_image(y_train,
                                y_test,
                                y_train_preds_lr,
                                y_train_preds_rf,
                                y_test_preds_lr,
                                y_test_preds_rf):
    '''
    produces classification report for training and testing results and stores report as image
    in images folder
    input:
            y_train: training response values
            y_test:  test response values
            y_train_preds_lr: training predictions from logistic regression
            y_train_preds_rf: training predictions from random forest
            y_test_preds_lr: test predictions from logistic regression
            y_test_preds_rf: test predictions from random forest

    output:
             None
    '''

    # Create directory if it doesn't exist
    os.makedirs('images/results', exist_ok=True)

    # Random Forest Classification Report
    plt.figure(figsize=(10, 8))
    plt.text(0.01, 1.05, 'Random Forest Train', {'fontsize': 12, 'fontweight': 'bold'},
             fontproperties='monospace', transform=plt.gca().transAxes)
    plt.text(0.01, 0.5, str(classification_report(y_train, y_train_preds_rf)),
             {'fontsize': 10}, fontproperties='monospace', transform=plt.gca().transAxes)
    plt.text(0.01, 0.45, 'Random Forest Test', {'fontsize': 12, 'fontweight': 'bold'},
             fontproperties='monospace', transform=plt.gca().transAxes)
    plt.text(0.01, 0.05, str(classification_report(y_test, y_test_preds_rf)),
             {'fontsize': 10}, fontproperties='monospace', transform=plt.gca().transAxes)
    plt.axis('off')
    plt.savefig('images/results/rf_classification_report.png',
                bbox_inches='tight', dpi=100)
    plt.close()

    # Logistic Regression Classification Report
    plt.figure(figsize=(10, 8))
    plt.text(0.01, 1.05, 'Logistic Regression Train', {'fontsize': 12, 'fontweight': 'bold'},
             fontproperties='monospace', transform=plt.gca().transAxes)
    plt.text(0.01, 0.5, str(classification_report(y_train, y_train_preds_lr)),
             {'fontsize': 10}, fontproperties='monospace', transform=plt.gca().transAxes)
    plt.text(0.01, 0.45, 'Logistic Regression Test', {'fontsize': 12, 'fontweight': 'bold'},
             fontproperties='monospace', transform=plt.gca().transAxes)
    plt.text(0.01, 0.05, str(classification_report(y_test, y_test_preds_lr)),
             {'fontsize': 10}, fontproperties='monospace', transform=plt.gca().transAxes)
    plt.axis('off')
    plt.savefig('images/results/lr_classification_report.png',
                bbox_inches='tight', dpi=100)
    plt.close()


def feature_importance_plot(model, X_data, output_pth = 'images/results'):
    '''
    creates and stores the feature importances in pth
    input:
            model: model object containing feature_importances_
            X_data: pandas dataframe of X values
            output_pth: path to store the figure

    output:
             None
    '''
    # Calculate feature importances
    importances = model.feature_importances_
    # Sort feature importances in descending order
    indices = np.argsort(importances)[::-1]

    # Rearrange feature names so they match the sorted feature importances
    names = [X_data.columns[i] for i in indices]

    # Create plot
    plt.figure(figsize=(20, 5))

    # Create plot title
    plt.title("Feature Importance")
    plt.ylabel('Importance')

    # Add bars
    plt.bar(range(X_data.shape[1]), importances[indices])

    # Add feature names as x-axis labels
    plt.xticks(range(X_data.shape[1]), names, rotation=90)
    plt.savefig(output_pth + '/feature_imortance_plot.png',
                bbox_inches='tight', dpi=100)
    plt.close()



def train_models(X_train, X_test, y_train, y_test):
    '''
    train, store model results: images + scores, and store models
    input:
              X_train: X training data
              X_test: X testing data
              y_train: y training data
              y_test: y testing data
    output:
              None
    '''
    # grid search
    rfc = RandomForestClassifier(random_state=42)
    # Use a different solver if the default 'lbfgs' fails to converge
    # Reference: https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression
    lrc = LogisticRegression(solver='lbfgs', max_iter=3000)

    param_grid = {
        'n_estimators': [200, 500],
        'max_features': ['auto', 'sqrt'],
        'max_depth': [4, 5, 100],
        'criterion': ['gini', 'entropy']
    }

    cv_rfc = GridSearchCV(estimator=rfc, param_grid=param_grid, cv=5)
    cv_rfc.fit(X_train, y_train)

    lrc.fit(X_train, y_train)

    y_train_preds_rf = cv_rfc.best_estimator_.predict(X_train)
    y_test_preds_rf = cv_rfc.best_estimator_.predict(X_test)

    y_train_preds_lr = lrc.predict(X_train)
    y_test_preds_lr = lrc.predict(X_test)

    # save best model
    joblib.dump(cv_rfc.best_estimator_, './models/rfc_model.pkl')
    joblib.dump(lrc, './models/logistic_model.pkl')

    classification_report_image(y_train,
                                y_test,
                                y_train_preds_lr,
                                y_train_preds_rf,
                                y_test_preds_lr,
                                y_test_preds_rf)


    # plots
    plt.figure(figsize=(15, 8))
    RocCurveDisplay.from_estimator(lrc, X_test, y_test)
    axes_1 = plt.gca()
    RocCurveDisplay.from_estimator(cv_rfc.best_estimator_,
                                               X_test, y_test, ax=axes_1, alpha=0.8)
    plt.savefig('images/results/ROC.png')
    plt.close()

    feature_importance_plot(cv_rfc.best_estimator_, X_test)


if __name__ == "__main__":

    df_main = import_data('data/bank_data.csv')
    perform_eda(df_main)
    X_train_main, X_test_main, y_train_main, y_test_main = perform_feature_engineering(df_main, [])
    train_models(X_train_main, X_test_main, y_train_main, y_test_main)
