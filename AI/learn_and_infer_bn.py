

import pandas as pd
import numpy as np
from pgmpy.models import DiscreteBayesianNetwork as BayesianNetwork
from pgmpy.inference import VariableElimination
from pgmpy.estimators import HillClimbSearch, MaximumLikelihoodEstimator
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

# Try to import a scoring class
_scoring = None
try:
    from pgmpy.estimators import BicScore as _BicScore
    _scoring = ("bic", _BicScore)
except Exception:
    try:
        from pgmpy.estimators import BDeuScore as _BDeuScore
        _scoring = ("bdeu", _BDeuScore)
    except Exception:
        _scoring = None


def load_and_preprocess(path):
    """
    Load Titanic dataset and preprocess into discrete features for Bayesian Network.
    """
    df = pd.read_csv(
        path,
        header=0,   # treat first row as headers
        na_values=['', 'NaN', 'nan', None]
    )

    # Keep only useful columns
    df = df[['Survived', 'Pclass', 'Sex', 'Age', 'Fare', 'Embarked']]

    # Handle missing values
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    df['Age'] = df['Age'].fillna(df['Age'].median())

    df['Fare'] = pd.to_numeric(df['Fare'], errors='coerce')
    df['Fare'] = df['Fare'].fillna(df['Fare'].median())

    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode().iloc[0])

    # Discretize Age
    df['Age_cat'] = pd.cut(
        df['Age'],
        bins=[-1, 12, 18, 60, 200],
        labels=['Child', 'Teen', 'Adult', 'Senior']
    )

    # Discretize Fare
    try:
        df['Fare_cat'] = pd.qcut(
            df['Fare'].rank(method='first'),
            4,
            labels=['Low', 'Medium', 'High', 'Very_High']
        )
    except Exception:
        df['Fare_cat'] = pd.cut(
            df['Fare'],
            bins=4,
            labels=['Low', 'Medium', 'High', 'Very_High']
        )

    # Keep only discrete columns
    df2 = df[['Survived', 'Pclass', 'Sex', 'Age_cat', 'Fare_cat', 'Embarked']].copy()

    # Convert all columns to string (pgmpy expects discrete states as strings)
    for col in df2.columns:
        df2[col] = df2[col].astype(str)

    return df2.reset_index(drop=True)


def learn_structure(dataframe):
    hc = HillClimbSearch(dataframe)
    if _scoring is None:
        print("No scoring class found, using default HillClimbSearch.estimate()")
        best_model = hc.estimate()
    else:
        name, ScoreClass = _scoring
        print(f"Using scoring method: {name.upper()}")
        scorer = ScoreClass(dataframe)
        best_model = hc.estimate(scoring_method=scorer)
    return best_model


def fit_and_infer(model_edges, dataframe):
    model = BayesianNetwork(model_edges)
    model.fit(dataframe, estimator=MaximumLikelihoodEstimator)
    infer = VariableElimination(model)
    return model, infer


def example_queries(infer):
    print("\n---- Example inference queries ----\n")

    try:
        q1 = infer.query(variables=['Survived'])
        print("P(Survived):\n", q1)
    except Exception as e:
        print("Query 1 failed:", e)

    try:
        q2 = infer.query(variables=['Survived'], evidence={'Sex': 'female', 'Pclass': '1'})
        print("\nP(Survived | Sex=female, Pclass=1):\n", q2)
    except Exception as e:
        print("Query 2 failed:", e)

    try:
        q3 = infer.query(variables=['Survived'], evidence={'Age_cat': 'Child', 'Fare_cat': 'High'})
        print("\nP(Survived | Age_cat=Child, Fare_cat=High):\n", q3)
    except Exception as e:
        print("Query 3 failed:", e)


def main(csv_path):
    print("Loading and preprocessing data...")
    df = load_and_preprocess(csv_path)
    print("Data snapshot:\n", df.head())

    print("\nLearning structure...")
    best_model = learn_structure(df)
    print("Learned edges:\n", best_model.edges())

    print("\nFitting parameters and preparing inference engine...")
    model, infer = fit_and_infer(best_model.edges(), df)

    print("\nModel nodes:", model.nodes())
    print("Model edges:", model.edges())

    example_queries(infer)
    print("\nDone.")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python learn_and_infer_bn.py path/to/train.csv")
    else:
        main(sys.argv[1])