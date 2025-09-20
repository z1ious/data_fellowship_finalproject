import pandas as pd

def minimize_data(sample):
    # Simulate converting dict to DataFrame
    df = pd.DataFrame([sample])

    # Keep only necessary columns
    df = df[['name', 'age']]  # Drop 'email' as an example

    # Filter rows (e.g., age must be over 18)
    df = df[df['age'] > 18]

    # Convert back to dict
    minimized = df.to_dict(orient='records')[0]
    return minimized