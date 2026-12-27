import pandas as pd

data = {
    "feature": [
        "Product Detail Page Improvement",
        "Personalised Cart Reminders",
        "Checkout Simplification",
        "Personalised Recommendations",
        "Loyalty Programme"
    ],

    "reach": [
        500000,
        134340,
        200000,
        1151944,
        347118
    ],

    "impact": [2, 2, 2, 1, 1],

    "confidence": [0.70, 0.80, 0.60, 0.60, 0.60],

    "effort": [4, 1.5, 4, 6, 5]
}

df = pd.DataFrame(data)

df["rice_score"] = (
    df["reach"] *
    df["impact"] *
    df["confidence"]
) / df["effort"]

df["rice_score"] = df["rice_score"].round(2)

df = df.sort_values(
    by="rice_score",
    ascending=False
).reset_index(drop=True)

df["priority"] = df.index + 1

print(df.to_string(index=False))

df["roadmap"] = df["priority"].map({
    1: "Now",
    2: "Now",
    3: "Next",
    4: "Next",
    5: "Later"
})

df.to_csv(
    "data/exports/rice_prioritisation.csv",
    index=False
)

print("\nRICE prioritisation completed")