# ScheduleIQ · Data guide

Original fictional college records. No institutional records or external dataset licences are involved. Run `python generate_data.py` to regenerate the seven CSVs and overwrite local edits. IDs are strings except integer slot_id. All durations use one-hour periods. Department codes CSE, AI & DS, ENTC and ME represent computer science, AI and data science, electronics and telecommunication, and mechanical engineering.

|File and dimensions|Field definitions|
|---|---|
|faculty.csv · 20 × 4|faculty_id key, faculty_name fictional display name, department code, maximum_weekly_hours integer load cap|
|subjects.csv · 24 × 6|subject_id key, subject_name title, department code, subject_type Theory or Lab, sessions_per_week integer frequency, duration_periods integer length|
|rooms.csv · 14 × 4|room_id key, room_name display label, room_type Theory or Lab, capacity integer seats|
|divisions.csv · 8 × 4|division_id cohort key, department code, semester integer term, student_count integer enrolment|
|timeslots.csv · 30 × 5|slot_id zero-based chronological index, weekday Mon–Fri, period 1–6, start_time and end_time local HH:MM|
|availability.csv · 600 × 3|faculty_id and slot_id composite key, available 1 for eligible and 0 for blocked|
|teaching_assignments.csv · 48 × 4|assignment_id key, faculty_id instructor, subject_id course, division_id cohort|

For example `S00A,F00,S00,CSE-A` expands into two weekly sessions. No target labels are supplied. The decision variables are the room and start slot for each of 96 sessions. Lunch separates 11–12 from 13–14. Teaching labs share a general room pool. Preserve the day-major slot order and six slots per day.

