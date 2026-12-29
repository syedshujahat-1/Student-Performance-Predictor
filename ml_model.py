from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from data_cleaner import DataCleaner
from rule_engine import RuleEngine

FEATURES = ["Attendance_%", "Quiz_%", "Assignment_%", "Midterm_%"]
LABELS = ["Likely Pass", "At Risk", "Likely Fail"]


def compare(df):
    """Compare the rules and a Decision Tree on the SAME test students."""
    df = df[df["Final_Result"].isin(LABELS)]
    if len(df) < 20 or df["Final_Result"].value_counts().min() < 2:
        raise ValueError("Need 20+ labelled students and 2+ students in each label.")

    train, test = train_test_split(df, test_size=0.25, random_state=42,
                                   stratify=df["Final_Result"])
    tree = DecisionTreeClassifier(max_depth=4, random_state=42)
    tree.fit(train[FEATURES], train["Final_Result"])
    tree_result = tree.predict(test[FEATURES])

    cleaner, engine = DataCleaner(), RuleEngine()
    rule_result = [engine.predict(cleaner.to_student(row))[0]
                   for _, row in test.iterrows()]

    return {
        "Test students": len(test),
        "Rule accuracy": accuracy_score(test["Final_Result"], rule_result),
        "Tree accuracy": accuracy_score(test["Final_Result"], tree_result),
        "Rule-Tree agreement": accuracy_score(rule_result, tree_result),
    }
