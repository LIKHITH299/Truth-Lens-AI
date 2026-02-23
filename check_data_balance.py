import pandas as pd

# Load datasets
fake_df = pd.read_csv('backend/model/data/Fake.csv')
true_df = pd.read_csv('backend/model/data/True.csv')

print("=== DATASET BALANCE ANALYSIS ===")
print(f"Fake news samples: {len(fake_df)}")
print(f"Real news samples: {len(true_df)}")
print(f"Total samples: {len(fake_df) + len(true_df)}")
print(f"Ratio Fake:Real = {len(fake_df)/len(true_df):.2f}:1")
print(f"Fake percentage: {len(fake_df)/(len(fake_df)+len(true_df))*100:.1f}%")
print(f"Real percentage: {len(true_df)/(len(fake_df)+len(true_df))*100:.1f}%")

# Check sample texts
print("\n=== SAMPLE TEXTS ===")
print("FAKE NEWS SAMPLES:")
for i in range(3):
    print(f"{i+1}. {fake_df.iloc[i]['text'][:100]}...")

print("\nREAL NEWS SAMPLES:")
for i in range(3):
    print(f"{i+1}. {true_df.iloc[i]['text'][:100]}...")

# Check text length distribution
print("\n=== TEXT LENGTH ANALYSIS ===")
fake_lengths = fake_df['text'].str.len()
true_lengths = true_df['text'].str.len()

print(f"Fake news avg length: {fake_lengths.mean():.1f} chars")
print(f"Real news avg length: {true_lengths.mean():.1f} chars")
print(f"Fake news median length: {fake_lengths.median():.1f} chars")
print(f"Real news median length: {true_lengths.median():.1f} chars")
