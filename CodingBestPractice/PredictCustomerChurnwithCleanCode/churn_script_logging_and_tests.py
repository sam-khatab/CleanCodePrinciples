import os
import logging
import churn_library as cls

logging.basicConfig(
    filename='./logs/churn_library.log',
    level = logging.INFO,
    filemode='w',
    format='%(name)s - %(levelname)s - %(message)s')

def test_import(import_data):
	'''
	test data import - this example is completed for you to assist with the other test functions
	'''
	try:
		df = import_data("./data/bank_data.csv")
	except FileNotFoundError as err:
		logging.error("Testing import_eda: The file wasn't found")
		raise err

	try:
		assert df.shape[0] > 0
		assert df.shape[1] > 0
		logging.info("Testing import_data: SUCCESS")
	except AssertionError as err:
		logging.error("Testing import_data: The file doesn't appear to have rows and columns")
		raise err


def test_eda(perform_eda):
	'''
	test perform eda function
	'''
	df = cls.import_data("./data/bank_data.csv")
	perform_eda(df)
	try:
		assert os.path.exists('images/eda/customer_age_histogram.png')
	except AssertionError as err:
		logging.error("Testing perform_eda: customer_age_histogram.png was not found in images/eda/")
		raise err

	try:
		assert os.path.exists('images/eda/marital_status_histogram.png')
	except AssertionError as err:
		logging.error("Testing perform_eda: marital_status_histogram.png was not found in images/eda/")
		raise err
        
	try:
		assert os.path.exists('images/eda/total_trans_ct_histogram.png')
	except AssertionError as err:
		logging.error("Testing perform_eda: total_trans_ct_histogram.png was not found in images/eda/")
		raise err

	try:
		assert os.path.exists('images/eda/heatmap.png')
		logging.info("Testing perform_eda: SUCCESS")
	except AssertionError as err:
		logging.error("Testing perform_eda: heatmap.png was not found in images/eda/")
		raise err
        


def test_encoder_helper(encoder_helper):
	'''
	test encoder helper
	'''
	cat_columns = [
    'Gender',
    'Education_Level',
    'Marital_Status',
    'Income_Category',
    'Card_Category']
	df = cls.import_data("./data/bank_data.csv")
	df = encoder_helper(df, cat_columns, [])


	for cat in cat_columns:
		try:
			assert cat + '_Churn' in df.columns, f"Testing encoder_helper: {cat + '_Churn'} column not found in dataframe after encoding"
		except AssertionError as err:
			logging.error(f"Testing encoder_helper: {cat + '_Churn'} column not found in dataframe after encoding")
			raise err
	else:
		logging.info("Testing encoder_helper: SUCCESS")


def test_perform_feature_engineering(perform_feature_engineering):
	'''
	test perform_feature_engineering
	'''
	cat_columns = [
    'Gender',
    'Education_Level',
    'Marital_Status',
    'Income_Category',
    'Card_Category']
	df = cls.import_data("./data/bank_data.csv")
	df = cls.encoder_helper(df, cat_columns, [])
	X_train, X_test, y_train, y_test = perform_feature_engineering(df, [])
	try:
		assert X_train.shape[0] > 0, "Train features have no rows after feature engineering"
		assert X_train.shape[1] > 0, "Train features have no columns after feature engineering"
		assert X_test.shape[0] > 0, "Test features have no rows after feature engineering"
		assert X_test.shape[1] > 0, "Test features have no columns after feature engineering"
		assert y_train.shape[0] > 0, "Train target has no rows after feature engineering"
		assert y_test.shape[0] > 0, "Test target has no rows after feature engineering"
	except AssertionError as err:
		logging.error()
		raise err
	for cat in cat_columns:
		try:
			assert cat in df.columns, f"Testing feature_engineering: {cat} column not found in dataframe after encoding"
		except AssertionError as err:
			logging.error(f"Testing encoder_helper: {cat} column not found in dataframe after encoding")
			raise err
	else:
		logging.info("Testing perform_feature_engineering: SUCCESS")



def test_train_models(train_models):
	'''
	test train_models
	'''
	try:
		assert os.path.exists('./models/rfc_model.pkl')
		logging.info("Testing train_models: Random Forest model file found")
	except AssertionError as err:
		logging.error("Testing train_models: Random Forest model file not found")
		raise err
	try:
		assert('./models/logistic_model.pkl')
		logging.info("Testing train_models: Logistic Regression model file found")
	except AssertionError as err:
		logging.error("Testing train_models: Logistic Regression model file not found")
		raise err


if __name__ == "__main__":
	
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
	  
	test_import(cls.import_data)
	test_eda(cls.perform_eda)
	test_encoder_helper(cls.encoder_helper)
	test_perform_feature_engineering(cls.perform_feature_engineering)
	test_train_models(cls.train_models)








