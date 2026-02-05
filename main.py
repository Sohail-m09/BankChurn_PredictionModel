from src.data_ingestion import data_ingestion
from src.data_preprocessing import data_preprocessing
from src.model_build import model_build
from src.model_evaluation import model_evaluation

def main():
    # Step1: Data Ingestion
    df = data_ingestion()

    # Step2: Data Preprocessing

    X_train, X_test, y_train, y_test = data_preprocessing(df)
    print(X_train)
    

if __name__ == "__main__":
    main()
