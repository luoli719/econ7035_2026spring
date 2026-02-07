import argparse
import pandas as pd
import sys

def main():
    # Set up argument parsing
    parser = argparse.ArgumentParser(description="Clean and merge respondent data.")
    parser.add_argument('input1', type=str, help='Path to respondent_contact.csv')
    parser.add_argument('input2', type=str, help='Path to respondent_other.csv')
    parser.add_argument('output', type=str, help='Path to the output file')

    args = parser.parse_args()

    try:
        # Load the datasets
        print(f"Reading files: {args.input1} and {args.input2}...")
        df_contact = pd.read_csv(args.input1)
        df_other = pd.read_csv(args.input2)

        # Step 1: Merge the two files
        # Merge on 'respondent_id' from first file and 'id' from second file.
        # 'inner' join keeps only respondents appearing in both files.
        merged_df = pd.merge(
            df_contact,
            df_other,
            left_on='respondent_id',
            right_on='id',
            how='inner'
        )

        # Drop the redundant 'id' column (from the second file), keeping 'respondent_id'
        if 'id' in merged_df.columns:
            merged_df.drop(columns=['id'], inplace=True)

        # Step 2: Drop rows with any missing values
        initial_count = len(merged_df)
        merged_df.dropna(inplace=True)
        print(f"Dropped {initial_count - len(merged_df)} rows containing missing values.")

        # Step 3: Drop respondents if job contains 'insurance' or 'Insurance'
        # We assume the column name is 'job'. We use the bitwise NOT operator (~)
        # combined with str.contains to filter these out.
        if 'job' in merged_df.columns:
            merged_df = merged_df[~merged_df['job'].str.contains('insurance|Insurance', na=False)]
        else:
            print("Warning: 'job' column not found. Skipping job filtering step.")

        # Step 4: Save the cleaned data
        merged_df.to_csv(args.output, index=False)
        print(f"Success! Cleaned data saved to: {args.output}")
        # Task 3: Print the shape of the output file
        print(f"\nOutput file created successfully!")
        print(f"Shape of cleaned data: {merged_df.shape[0]} rows, {merged_df.shape[1]} columns")

    except FileNotFoundError as e:
        print(f"Error: File not found. {e}")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()