1. Data Ingestion & Checking: It loads raw student records (attendance, tasks, test scores) and verifies that the data is clean, formatted correctly, and missing no values.

2. Score Standardization: It converts raw activity counts (like diary entries and tasks) into 100-point scales. This allows them to be fairly averaged with standard test grades to generate one unified Final Readiness Score for each student.

3. Categorization: It uses conditional logic to assign every student into one of four performance bands (Support, Developing, Strong, or Excellent) based on their calculated final score.

4. Actionable Insights: It analyzes the newly processed data to automatically report three key metrics: the average score per department, the single top-performing student, and a filtered list of students who need immediate academic "Support."