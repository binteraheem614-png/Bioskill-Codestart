# ============================================================
# BioSkillz CodeStart — Python Foundations | Batch 01
# COMBINED TASK 07 + TASK 08
# Name: Iqra Raheem
# GitHub username: binteraheem614-png
# Date: 11-12-2026
# ============================================================
# Keep students.csv in the same folder. Install if needed:
# pip install numpy pandas openpyxl
# ============================================================

import numpy as np
import pandas as pd
from pathlib import Path

print('\n' + '=' * 55 + '\nTASK 07: NUMPY & PANDAS\n' + '=' * 55)

# PART A — Exercise 1: output predictions
print(np.array([1, 2, 3]) * 2)       # [2 4 6]
print([1, 2, 3] * 2)                 # [1, 2, 3, 1, 2, 3]
a = np.array([4, 8, 6]); print(a.mean())  # 6.0
a = np.array([5, 12, 8]); print(a[a > 6]) # [12 8]

csv_path = Path('students.csv')
if not csv_path.exists():
    raise FileNotFoundError('Download students.csv from the CodeStart GitHub repository and put it beside this Python file.')
df = pd.read_csv(csv_path)
print(df.shape)                       # Expected for supplied data: (6, 5)
print(df['python'].max())             # Expected: 95

# PART A — Exercise 2: four fixes
print('\nExercise 2 — fixed code')
print(df.head())                       # Fix 1: call head() with parentheses
print(df['python'].mean())             # Fix 2: use lowercase column name python
top = df[(df['python'] >= 80) & (df['group'] == 'B')]  # Fix 3: use & and parenthesized conditions
print(top)
ranked = df.sort_values('python', ascending=False)     # Fix 4: False is capitalized
print(ranked)

# PART A — Exercise 3: attendance
print('\nExercise 3 — attendance check')
print('Average attendance:', round(df['attendance'].mean(), 2))
print(df.loc[df['attendance'] < 80, ['name', 'attendance']])
df['passed'] = df['python'] >= 50
df.to_csv('results.csv', index=False)
print('Saved results.csv')
print('Average attendance by group:')
print(df.groupby('group')['attendance'].mean())  # Bonus

# PART B — Task 1: NumPy marks
print('\nTask 1 — NumPy marks')
marks = np.array([72, 95, 64, 88, 45, 81, 77, 90])
print('Mean:', marks.mean(), 'Max:', marks.max(), 'Min:', marks.min())
print('Above mean:', marks[marks > marks.mean()])
print('80 or more:', np.sum(marks >= 80))
print('With bonus:', marks + 5)

# PART B — Task 2: output predictions
print('\nTask 2 — predictions')
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))  # [11 22 33]
a = np.array([4, 7, 9, 2]); print(a[a % 2 == 0])      # [4 2]
print(np.arange(1, 6))                                # [1 2 3 4 5]
df_example = pd.DataFrame({'x': [1, 2, 3], 'y': [4, 5, 6]})
print(df_example.shape)                               # (3, 2)
print(df_example['y'].sum())                          # 15
print(len(df_example[df_example['x'] > 1]))            # 2

# PART B — Task 3: four fixes
print('\nTask 3 — fixed code')
print(df.shape)                         # Fix 1: shape is an attribute, not shape()
avg = df['python'].mean()               # Fix 2: call mean()
print('Average:', avg)
good = df[(df['attendance'] > 80) & (df['python'] > 60)]  # Fix 3: parentheses and &
good.to_csv('good.csv', index=False)    # Fix 4: False is capitalized
print('Saved good.csv')

# PART B — Task 4: analyse students.csv
print('\nTask 4 — analyse students.csv')
print('Rows and columns:', df.shape)
print('First 3 rows:\n', df.head(3))
topper = df.loc[df['python'].idxmax()]
print('Topper:', topper['name'], topper['python'])
print('Average Python:', df['python'].mean())
print('Average Biology:', df['biology'].mean())
print('Missing values:\n', df.isna().sum())
print('Python average by group:\n', df.groupby('group')['python'].mean())

def get_grade(mark):
    """Return a letter grade based on a mark out of 100."""
    if mark >= 90: return 'A'
    elif mark >= 80: return 'B'
    elif mark >= 70: return 'C'
    elif mark >= 50: return 'D'
    return 'F'

df['grade'] = df['python'].apply(get_grade)
df.sort_values('python', ascending=False).to_excel('class_report.xlsx', index=False)
print('Saved class_report.xlsx')

# PART B — Task 5: biology field dataset (DNA samples)
print('\nTask 5 — DNA sample dataset')
dna_df = pd.DataFrame({
    'sample': ['S1', 'S2', 'S3', 'S4', 'S5', 'S6'],
    'gene': ['HBB', 'HBB', 'HBB', 'HBA1', 'HBA1', 'HBA1'],
    'gc_percent': [42.5, 48.0, 51.2, 44.5, 53.0, 49.5],
    'sequence_length': [450, 520, 480, 400, 510, 460]
})
print(dna_df.head())                   # Show first rows
print(dna_df.describe())               # Descriptive statistics
print(dna_df[dna_df['gc_percent'] > 48]) # Filter GC > 48%
print(dna_df.sort_values('gc_percent', ascending=False)) # Sort
print(dna_df.groupby('gene')['gc_percent'].mean())        # Group by gene
dna_df.sort_values('gc_percent', ascending=False).to_csv('dna_sample_report.csv', index=False)
print('Saved dna_sample_report.csv')

# ============================================================
# TASK 08: GIT & GITHUB
# ============================================================
print('\n' + '=' * 55 + '\nTASK 08: GIT & GITHUB\n' + '=' * 55)

# PART A — Exercise 1
# Correct order: C, B, D, A (status, add, commit, push)
ex1_order = 'C, B, D, A'
ex1_answer_1 = 'After git init, git status says there are no commits yet and lists the two files as untracked.'
ex1_answer_2 = 'No. A commit is stored locally; it reaches GitHub after git push.'
ex1_answer_3 = 'The dot means all changes in the current directory and its subdirectories, except ignored files.'
print('Exercise 1 order:', ex1_order)
print(ex1_answer_1); print(ex1_answer_2); print(ex1_answer_3)

# PART A — Exercise 2: causes and fixes
ex2_error_1 = 'Author identity unknown: configure identity with git config --global user.name "Iqra Raheem" and git config --global user.email "YOUR_GITHUB_EMAIL".'
ex2_error_2 = 'src refspec main does not match: no local main branch/commit exists. Make a commit, rename branch with git branch -M main, then push.'
ex2_error_3 = 'Not a git repository: terminal is outside the repo. Use cd to enter the project folder, then run git add .' 
ex2_error_4 = 'Remote has commits missing locally. Run git pull --rebase origin main, resolve conflicts if any, then git push.'
print('\nExercise 2 answers:')
for answer in [ex2_error_1, ex2_error_2, ex2_error_3, ex2_error_4]: print('-', answer)

# PART A — Exercise 3: verify this URL against your actual GitHub page.
repo_link = 'https://github.com/binteraheem614-png/Bioskill-Codestart'
print('\nRepository URL to verify:', repo_link)

# PART B — Task 1: CHECK these filenames against your real repository.
t1_files_in_repo = [
    'iqra_khan_task_01.py', 'iqra_khan_task_02.py', 'iqra_khan_task_03.py',
    'iqra_raheem_task_05_06.py', 'iqra_raheem_task_07_08.py', 'README.md', '.gitignore'
]
print('\nTask 1 — filenames to verify:')
for filename in t1_files_in_repo: print('-', filename)

# PART B — Task 2: README title. Add this as the first line of README.md.
t2_readme_title = '# Iqra Raheem — BioSkillz CodeStart Python Foundations'
print('\nREADME first line:', t2_readme_title)
print('Website link to include: https://bioskillz.com/')

# PART B — Task 3: replace this with the REAL output of git log --oneline.
t3_git_log = '''PASTE YOUR REAL git log --oneline OUTPUT HERE'''

# PART B — Task 4: create a .gitignore file with these exact contents.
t4_gitignore = '''__pycache__/
.venv/'''

# PART B — Task 5: example commands; run them for real and check GitHub.
t5_commands = '''git clone https://github.com/binteraheem614-png/Bioskill-Codestart.git
cd Bioskill-Codestart
# Edit and save README.md
 git add README.md
git commit -m "Update README"
git push'''

# Summary check. Git log and clone test require your actual actions.
answers = {
    'Exercise 1 order': ex1_order,
    'Repo link': repo_link,
    'README title': t2_readme_title,
    'Git log': t3_git_log,
    '.gitignore': t4_gitignore,
    'Clone commands': t5_commands,
}
print('\nTask 08 completion check:')
for label, value in answers.items():
    status = 'needs your real GitHub evidence' if 'PASTE YOUR REAL' in value else 'answer/example provided'
    print(f'{label:<18} {status}')
print('Task files listed:', len(t1_files_in_repo), '(verify actual files in your repository)')
print('\nTask 07 generated files: results.csv, good.csv, class_report.xlsx, dna_sample_report.csv')
print('Combined Task 07 + Task 08 script finished.')
