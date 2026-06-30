def readiness_score(attendance_pct, diary_entries, task_count):
    # Base weightage logic out of 100 max:
    # Attendance: Max 40 points (attendance_pct * 0.40)
    # Diary Entries: Max 30 points (Assuming 15 entries is 100%, so entries * 2)
    # Tasks: Max 30 points (Assuming 10 tasks is 100%, so tasks * 3)
    
    att_score = attendance_pct * 0.40
    
    if diary_entries >= 15:
        diary_score = 30
    else:
        diary_score = diary_entries * 2
        
    if task_count >= 10:
        task_score = 30
    else:
        task_score = task_count * 3
        
    total_score = att_score + diary_score + task_score
    return round(total_score, 2)