![ScheduleIQ banner](assets/images/banner.jpg)

# ScheduleIQ · Evolutionary timetabling

**Building better schedules through intelligent optimization.**

Artificial Intelligence / Evolutionary optimization · JIT ACM Student Chapter · 15 Days Dev Challenge 2026  
25 December 2026 – 8 January 2027

[Overview](#overview) · [Setup](#setup) · [Usage](#usage) · [Algorithm](#algorithm) · [Architecture](#architecture) · [Inputs](#inputs) · [Evaluation](#evaluation) · [Notebook](#notebook) · [Testing](#testing) · [Troubleshooting](#troubleshooting) · [Contributing](#contributing) · [References](#references)

## Overview

How can departments share rooms and instructors across a week? Build a feasible placement, recombine by session identity and inspect the cost of the winning calendar.

This local lab is designed for engineering students studying evolutionary optimization. The goal is to trace one input from its original representation to an interpretable result and reproduce the experiment on a laptop.

## Setup

Use a modern 64-bit CPU and Python 3.11. As a planning estimate allow 4–8 GB of system RAM. This is a working allowance, not a measured minimum. No GPU or API key is required. Internet access is needed for the initial package installation. College tables are included. Higher population sizes and generation counts increase runtime.

Fork [jitacm/15-days-dev-artificial-intelligence](https://github.com/jitacm/15-days-dev-artificial-intelligence). Replace YOUR-USERNAME with your GitHub account. From a fork use the following commands. If using the ZIP, extract it and start at the final cd line from the folder containing the five projects.

```sh
git clone https://github.com/YOUR-USERNAME/15-days-dev-artificial-intelligence.git
cd 15-days-dev-artificial-intelligence
cd ScheduleIQ
```

Use a separate Python 3.11 environment in this directory. Check that python resolves to 3.11 before creating it.

```sh
python -m venv .venv
```

|Shell|Activation|
|---|---|
|Windows PowerShell|`.venv\Scripts\Activate.ps1`|
|Windows Command Prompt|`.venv\Scripts\activate.bat`|
|macOS or Linux|`source .venv/bin/activate`|




```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Usage

**Workspace** · Dashboard → Academic Data → Faculty Availability → Generate Timetable → Weekly Schedule → Optimization Analysis → About

Check the teaching assignments under Academic Data. Open Faculty Availability for Mira Verin. In Generate Timetable use the defaults, then select CSE-A in Weekly Schedule. Inspect the lunch row and lab blocks. Use Optimization Analysis to compare best and average fitness. Review all reported conflicts before interpreting a run.

## Algorithm

Maximize $-H-S/(S+500)$, where H counts hard errors and S is the soft penalty. With H = 0 and S = 500 fitness is −0.5, better than any candidate with a hard error. S sums squared daily division loads, internal free periods and four per repeated subject on a division day.

### Initialization and training

Seed 42 generates 24 randomized placements with collision-aware repair. A tournament of three selects each parent. Uniform crossover inherits by session key. Each placement mutates with probability 0.04 before repair. The best individual survives. Stop after 30 evaluated populations. Session state holds the latest calendar. No pretrained weights are involved.

## Architecture

The app starts from app.py. The sidebar selects a view on each rerun. Streamlit retains widget or run state in the current session and caches reusable data or models. Restart after editing source data.

```mermaid
flowchart TD
    A0["College tables"] --> A1["Session catalogue"]
    A1["Session catalogue"] --> A2["Population"]
    A2["Population"] --> A3["Selection and variation"]
    A3["Selection and variation"] --> A4["Calendar"]
```

### Dependencies

|Package and compatible versions|Role|
|---|---|
|numpy>=1.26,<2.2|Numerical arrays and reproducible computations|
|matplotlib>=3.8,<4|Notebook figures|
|pytest>=8,<10|Automated checks|
|notebook>=7,<8|Interactive experiments|
|streamlit>=1.52,<2|Local web interface and session state|
|pandas>=2.2,<3|Tabular inputs and analysis|
|pillow>=10|Local image loading|
|plotly>=5.24,<7|Interactive plots|

### Directory and file guide

All paths are relative to ScheduleIQ/. The table lists the shipped files.

|Path|Responsibility|
|---|---|
|.gitignore|Excludes transient environments, logs and run outputs|
|.streamlit/config.toml|Application and sidebar colors|
|CONTRIBUTING.md|Development and review conventions|
|README.md|Usage or input reference|
|app.py|Launch the ScheduleIQ Streamlit interface from the project directory.|
|assets/icons/favicon.png|Window or tab icon|
|assets/images/banner.jpg|Documentation panorama|
|assets/images/empty.jpg|Contextual illustration|
|assets/images/hero.jpg|Introductory artwork|
|assets/logo.svg|Local vector brand mark|
|assets/style.css|Typography, interaction states and spacing|
|data/README.md|Usage or input reference|
|data/availability.csv|Input table for availability|
|data/divisions.csv|Input table for divisions|
|data/faculty.csv|Input table for faculty|
|data/rooms.csv|Input table for rooms|
|data/subjects.csv|Input table for subjects|
|data/teaching_assignments.csv|Input table for teaching assignments|
|data/timeslots.csv|Input table for timeslots|
|generate_data.py|Write a fictional four-department college from deterministic allocations.|
|main.py|Run the default optimization and inspect convergence.|
|notebooks/ScheduleIQ.ipynb|Executable teaching experiment|
|requirements.txt|Runtime, notebook and testing dependencies|
|src/__init__.py|Building better schedules through intelligent optimization.|
|src/chromosome.py|An ordered map binds each session identity to one placement.|
|src/constraints.py|Count collisions per resource-period and score distribution within each day.|
|src/crossover.py|Uniform crossover aligned by session key.|
|src/data_loader.py|Validate relational inputs and compile the session catalogue.|
|src/fitness.py|Bound soft cost below one hard violation.|
|src/genetic_algorithm.py|Evolve a population with one elite and a fixed generation budget.|
|src/mutation.py|Resample individual placements without changing the required roster.|
|src/population.py|Place free sessions first where possible and repair conflicts after variation.|
|src/selection.py|Tournament selection on scored candidates.|
|src/visualization.py|Render workspace controls, result summaries and contextual guidance.|
|tests/test_chromosome.py|Checks sessions|
|tests/test_constraints.py|Checks collision, faculty, room, division, capacity, free, lab, lunch|
|tests/test_fitness.py|Checks priority, soft|

## Inputs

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

See the [standalone input reference](data/README.md). Generated illustrations in assets are decorative and excluded from all learning and evaluation.

## Evaluation

Run from the activated project directory after setup.

```sh
python main.py
```



The default run scheduled 96 sessions with zero hard violations and a soft penalty of 379. Fitness was −0.4312. Every extra overlapping resource-period contributes a violation. A missing or extra identity, workload breach, inadequate room, unavailable period or invalid boundary also counts. A zero count establishes feasibility only within the encoded rules.

## Notebook

Run `python -m jupyter notebook` in the activated environment. Open [the experiment](notebooks/ScheduleIQ.ipynb), select the environment's Python kernel, restart and run the cells in order. The first cell resolves imports from the project root or notebooks folder. Figures are calculated at runtime.

Each key identifies a required session. Its gene stores a room and starting slot. Check the missing-session diagnostic and compare best fitness with the population mean. Lower soft costs matter within the same hard count.

## Testing

Run `python -m pytest` from ScheduleIQ/. These automated checks use local inputs. The manual checklist below describes expected behavior. Restore defaults between independent cases.

|ID|Check|Input or action|Expected observation|
|---|---|---|---|
|T01|Open|Default|20 faculty|
|T02|Inspect|Subjects|24 rows|
|T03|Filter|F00|Unavailable first slot|
|T04|Check load|Mira Verin|12 allocated hours|
|T05|Before run|Weekly Schedule|Generation guidance|
|T06|Generate|Seed 42 defaults|Zero hard errors|
|T07|Select|CSE-A|Five weekdays|
|T08|Lunch|12 noon|No class|
|T09|Lab|Blue block|Consecutive periods|
|T10|Inspect|History|30 generations|
|T11|Elitism|Best curve|Nondecreasing|
|T12|Replay|Same seed|Identical placements|

## Troubleshooting

- Check `python --version` and `python -m pip --version` in the active shell. For missing packages reinstall with the requirements command. Use a fresh local environment if dependencies conflict.
- Launch from the folder containing this README. Preserve file names, case and relative paths. After data errors recover the original files from a clean copy.
- Close other notebooks if memory is tight. Restart the process to clear in-memory state. Load only trusted local artifacts.
- For an invalid allocation check foreign keys, lunch boundaries, instructor availability and room size. A positive hard count means the displayed candidate violates a rule.

## Responsible use

Fictional staff and fixed one-hour slots simplify policy. A feasible schedule can still distribute inconveniences unfairly. The best observed fitness gives no proof of global optimality. Use non-sensitive examples. Remove identifying details from shared outputs, notebook cells and screenshots. Results describe only the configured experiment.

## Contributing

Stop the app or open a second activated shell in the project folder. Start a branch before editing. Inspect the staged diff for generated data and secrets.

```sh
git switch -c work/short-description
python -m pytest
git add -p
git diff --cached
git commit -m "Describe the verified behavior change"
git push -u origin HEAD
```

Stage any intended new files explicitly by path. Open a pull request from the pushed branch to the upstream repository. **The pull request is the submission.**

See [CONTRIBUTING.md](CONTRIBUTING.md) for development conventions, evidence and review practices.

## References

[Python random module](https://docs.python.org/3/library/random.html) · [Genetic Algorithms in Search, Optimization and Machine Learning, Goldberg, 1989](https://search.worldcat.org/search?q=isbn%3A0201157675) · [Python 3.11](https://docs.python.org/3.11/) · [Jupyter](https://jupyter.org/)

### Acknowledgements

Thanks to the JIT ACM Student Chapter, the maintainers of the libraries listed above and the authors of the included synthetic examples.
