import pandas as pd

# 1. Load your spreadsheet
input_file = 'MAE 3153 - Team Contribution - Competition 2.csv'
df = pd.read_csv(input_file)

# 2. Define the constant identifier columns (Submitter info)
id_vars = ['Timestamp', 'Email Address', 'Reviewers Name', 'Team/Group Name']

# 3. Identify the repeating member columns (starts at index 4)
member_data = df.iloc[:, 4:]

# 4. Reshape the data
frames = []
# Each member has a block of 7 columns (Name + 6 metrics/comments)
for i in range(0, member_data.shape[1], 7):
    # Grab sub-table of submittor info + current member block
    chunk = pd.concat([df[id_vars], member_data.iloc[:, i:i + 7]], axis=1)

    # Rename columns to a standard set so they stack correctly
    chunk.columns = id_vars + [
        'Member Name', 'Peer Contribution', 'Technical Contribution',
        'Ownership and Initiative', 'Communication',
        'Reliability Under Pressure', 'General Comments'
    ]
    frames.append(chunk)

# 5. Combine and clean
final_df = pd.concat(frames, ignore_index=True)


# IMPLEMENTING "NA" LOGIC:
# This function defines what is considered an "empty" slot
def is_valid_member(name):
    if pd.isna(name):
        return False
    # Clean up the text and check for common placeholders
    name_str = str(name).strip().upper()
    placeholders = ['NA', 'N/A', '', 'NONE', 'NULL']
    return name_str not in placeholders


# Filter the list to only keep actual team members
final_df = final_df[final_df['Member Name'].apply(is_valid_member)]

# 6. Save the final file
final_df.to_csv('Reshaped_Team_Reviews_V2.csv', index=False)