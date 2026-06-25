import pandas as pd

input_path = "data/all_detailed_metrics_original.csv"

df = pd.read_csv(input_path)

result_df = (
    df.groupby("model", as_index=False).agg(
        {
            "precision": "mean",
            "recall": "mean",
            "f1": "mean",
            "TP": "sum",
            "FP": "sum",
            "TN": "sum",
            "FN": "sum",
        }
    )
    .sort_values("model")
)

result_df["accuracy"] = (
    (result_df["TP"] + result_df["TN"])
    / (result_df["TP"] + result_df["TN"] + result_df["FP"] + result_df["FN"])
)

result_df.to_csv("data/summarized_metrics.csv", index=False)
