from datasets import load_dataset
import pandas as pd
import os

# Download GoEmotions dataset
dataset = load_dataset("go_emotions", "simplified")

train = dataset["train"]
validation = dataset["validation"]
test = dataset["test"]

# Convert to DataFrames
train_df = pd.DataFrame(train)
val_df = pd.DataFrame(validation)
test_df = pd.DataFrame(test)

# Save as CSV
os.makedirs("ml/datasets", exist_ok=True)

train_df.to_csv("ml/datasets/train.csv", index=False)
val_df.to_csv("ml/datasets/validation.csv", index=False)
test_df.to_csv("ml/datasets/test.csv", index=False)

print("✅ Dataset downloaded successfully!")
print(f"Training samples: {len(train_df)}")
print(f"Validation samples: {len(val_df)}")
print(f"Test samples: {len(test_df)}")