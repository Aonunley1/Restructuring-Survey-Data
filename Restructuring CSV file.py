import pandas as pd
import tkinter as tk
from tkinter import filedialog
import os


def get_file_paths():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    # 1. Select Input File
    input_path = filedialog.askopenfilename(
        title="Select the Team Contribution File",
        filetypes=[("CSV or Excel files", "*.csv *.xlsx *.xls")]
    )

    if not input_path:
        root.destroy()
        return None, None

    # 2. Select Output Destination (Defaulting to a suggested name)
    output_path = filedialog.asksaveasfilename(
        title="Save Reshaped File As...",
        initialdir=os.path.dirname(input_path),
        initialfile="Reshaped_Team_Reviews_Final.csv",
        defaultextension=".xlsx",
        filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx")]


    )

    root.destroy()
    return input_path, output_path


def main():
    input_file, output_file = get_file_paths()

    if not input_file or not output_file:
        print("Operation cancelled by user.")
        return

    # Load data
    df = pd.read_csv(input_file) if input_file.endswith('.csv') else pd.read_excel(input_file)

    # --- Processing Logic ---
    id_vars = ['Timestamp', 'Email Address', 'Reviewers Name', 'Team/Group Name']
    member_data = df.iloc[:, 4:]
    frames = []

    for i in range(0, member_data.shape[1], 7):
        chunk = pd.concat([df[id_vars], member_data.iloc[:, i:i + 7]], axis=1)
        chunk.columns = id_vars + [
            'Member Name', 'Peer Contribution', 'Technical Contribution',
            'Ownership and Initiative', 'Communication',
            'Reliability Under Pressure', 'General Comments'
        ]
        frames.append(chunk)

    final_df = pd.concat(frames, ignore_index=True)

    def is_valid_member(name):
        if pd.isna(name): return False
        name_str = str(name).strip().upper()
        return name_str not in ['NA', 'N/A', '', 'NONE', 'NULL']

    final_df = final_df[final_df['Member Name'].apply(is_valid_member)]

    # Save to the path chosen in the dialog
    final_df.to_csv(output_file, index=False)
    print(f"Success! Saved to: {output_file}")


if __name__ == "__main__":
    main()