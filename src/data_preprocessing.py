from imblearn.over_sampling import SMOTE
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
'''
Step-1:- Split the data intpo X and y 
Step-2:- Use train and test split
'''
def data_preprocessing(df):
    X = df.drop(columns = ['Exited'], axis = 1)
    y = df['Exited']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, random_state = 1)

    # Segregating numerical and categorical columns in X_train
    numerical_col1 = X_train.select_dtypes(exclude = 'object').columns
    categorical_col1 = X_train.select_dtypes(include = 'object').columns 
    numerical_col1
    categorical_col1
    X
    y

    for i in categorical_col1:
        oe = OneHotEncoder(handle_unknown = 'ignore', sparse_output = False)
        X_train[i] = oe.fit_transform(X_train[i])
        X_test[i] = oe.transform(X_test[i])

    # Using Scaling technique
    sc = MinMaxScaler()
    X_train[numerical_col1] = sc.fit_transform(X_train[numerical_col1])
    X_test[numerical_col1] = sc.transform(X_test[numerical_col1])

    # Now balancing the data using SMOTE
    sm = SMOTE()
    X_train, y_train = sm.fit_resample(X_train, y_train) # ON SEEN DATA ONLY
    y_train.value_counts()