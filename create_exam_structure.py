from pathlib import Path

root = Path.cwd() / "MindforgeAI_Exam_Workspace"

structure = [
    "Section_A/Q1_Workspace_Architecture/Q1_Solution.txt",
    "Section_A/Q1_Workspace_Architecture/Q1_Explanation.md",
    "Section_A/Q2_Data_Analytics_Pipeline/Q2_Solution.txt",
    "Section_A/Q2_Data_Analytics_Pipeline/Q2_Explanation.md",
    "Section_B/Q3_Variables_Memory/Q3_Solution.py",
    "Section_B/Q3_Variables_Memory/Q3_Explanation.md",
    "Section_B/Q4_Control_Flow/Q4_Solution.py",
    "Section_B/Q4_Control_Flow/Q4_Explanation.md",
    "Section_B/Q5_Loop_Function/Q5_Solution.py",
    "Section_B/Q5_Loop_Function/Q5_Explanation.md",
    "Section_C/Practical_Notebook/Section_C_Notebook.ipynb",
    "Section_C/Practical_Notebook/Notebook_Explanation.md",
    "Section_C/Practical_Notebook/week_2_3_exam_student_signals.csv",
    "Section_D/Data_Analytics_Interpretation/Interpretation_Answers.md",
    "Section_E/mindforgeai-exam-2-sneha-wale/README.md",
    "Section_E/mindforgeai-exam-2-sneha-wale/data",
    "Section_E/mindforgeai-exam-2-sneha-wale/notebooks",
    "Section_E/mindforgeai-exam-2-sneha-wale/screenshots",
    "Section_F/Submission_Links/Portal_Links_Explanation.md",
]

for rel_path in structure:
    path = root / rel_path
    if path.suffix == "":
        path.mkdir(parents=True, exist_ok=True)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)

print(f"Created workspace structure at {root}")
