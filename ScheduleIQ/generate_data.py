"""Write a fictional four-department college from deterministic allocations."""

from pathlib import Path
import pandas as pd

SCHEMA = {
    "faculty": "faculty_id faculty_name department maximum_weekly_hours",
    "subjects": "subject_id subject_name department subject_type sessions_per_week duration_periods",
    "rooms": "room_id room_name room_type capacity",
    "divisions": "division_id department semester student_count",
    "timeslots": "slot_id weekday period start_time end_time",
    "availability": "faculty_id slot_id available",
    "teaching_assignments": "assignment_id faculty_id subject_id division_id",
}


def generate():
    rows = {k: [] for k in SCHEMA}
    for d, day in enumerate("Mon Tue Wed Thu Fri".split()):
        for p, h in enumerate([9, 10, 11, 13, 14, 15]):
            rows["timeslots"].append(
                (d * 6 + p, day, p + 1, f"{h:02}:00", f"{h+1:02}:00")
            )
    for r in range(14):
        rows["rooms"].append(
            (
                f"R{r}",
                f"Hall {101+r}" if r < 10 else f"Lab {r-9}",
                "Theory" if r < 10 else "Lab",
                36 if r < 2 else 64,
            )
        )
    courses = {
        "CSE": "Algorithms|Databases|Networks|Systems|Logic|Programming Lab",
        "AI & DS": "Statistics|Linear Algebra|Learning|Inference|Data Ethics|Data Lab",
        "ENTC": "Signals|Circuits|Antennas|Control|Sensors|Electronics Lab",
        "ME": "Dynamics|Materials|Fluids|Thermodynamics|Design|Mechanics Lab",
    }
    for i, (dept, names) in enumerate(courses.items()):
        for k in range(5):
            f = f"F{i}{k}"
            rows["faculty"].append(
                (
                    f,
                    ["Mira", "Niko", "Asha", "Dev", "Lina"][k]
                    + " "
                    + ["Verin", "Korin", "Meru", "Tanor"][i],
                    dept,
                    16,
                )
            )
            for t in range(30):
                rows["availability"].append((f, t, int((t + i + 2 * k) % 9 != 0)))
        for suffix, n in zip("AB", [35, 46]):
            div = dept + "-" + suffix
            rows["divisions"].append((div, dept, 4, n))
        for j, name in enumerate(names.split("|")):
            sub = f"S{i}{j}"
            rows["subjects"].append(
                (sub, name, dept, "Lab" if j == 5 else "Theory", 2, 2 if j == 5 else 1)
            )
            for suffix in "AB":
                rows["teaching_assignments"].append(
                    (sub + suffix, f"F{i}{j%5}", sub, dept + "-" + suffix)
                )
    for name, data in rows.items():
        pd.DataFrame(data, columns=SCHEMA[name].split()).to_csv(
            Path(__file__).parent / "data" / (name + ".csv"), index=False
        )


if __name__ == "__main__":
    generate()
