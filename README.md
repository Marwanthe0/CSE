# CSE Undergraduate Coursework and Academic Archive

Structured repository containing undergraduate coursework, lab implementations, projects, study notes, thesis resources, and academic records for the B.Sc. (Engineering) in Computer Science and Engineering at Jashore University of Science and Technology (JUST), Session 2022 to 2023.

## Repository Structure

```text
CSE/
├── Documents/                # Admit cards, certificates, CVs, marksheets, fee receipts, higher study (38 files)
├── First Year/
│   ├── 1-1/                  # Discrete Math, Calculus, Chemistry, EEE, Bangladesh Studies, IELTS, SAT (124 files)
│   └── 1-2/                  # DSA, Diff. Eq. & Geometry, DLD, Electronic Devices, Drawing, Physics (72 files)
├── Second Year/
│   ├── 2-1/                  # Algorithms, OOP (Java), Architecture, Numerical Analysis, Matrices, HUM 2101 (157 files)
│   └── 2-2/                  # DBMS, Data Comm, DSD, Linear Algebra, Prob. & Stats, Business Psych, Project I (74 files)
├── Third Year/
│   ├── 3-1/                  # OS, Networks, Microprocessor (8086), Software Eng., Web Dev Lab, Ethics (213 files)
│   └── 3-2/                  # AI & ML, Compiler Design, IoT, Simulation, AIS, Project II (HotelManagement) (357 files)
├── Fourth Year/
│   └── 4-1/                  # Computer Graphics, Computer Security, Data Mining, BUS 4101, Thesis (133 files)
└── CSE_Curriculum.pdf        # Official B.Sc. (Engg.) in CSE curriculum and course outlines
```

## Quick Navigation

| Area | Highlights |
| :--- | :--- |
| [Documents](Documents/) | Academic letters, admit cards, CV versions, certificates, marksheets, semester fee receipts, Masters university list |
| [First Year / 1-1](First%20Year/1-1/) | CSE 1103, MATH 1101, CHEM 1101, EEE 1101/1102, HUM 1101, IELTS, SAT resources (Git LFS) |
| [First Year / 1-2](First%20Year/1-2/) | CSE 1201/1202, CSE 1203/1204, CSE 1206, EEE 1201/1202, MATH 1201, PHY 1201 |
| [Second Year / 2-1](Second%20Year/2-1/) | CSE 2101/2102, CSE 2103/2104, CSE 2105, CSE 2107/2108, MATH 2101, HUM 2101 |
| [Second Year / 2-2](Second%20Year/2-2/) | CSE 2201, CSE 2203/2204, CSE 2205, CSE 2208, MATH 2201, MATH 2203, HUM 2201 |
| [Third Year / 3-1](Third%20Year/3-1/) | CSE 3101/3102, CSE 3103/3104, CSE 3105/3106, CSE 3107/3108, CSE 3110, HUM 3101, PURE resources |
| [Third Year / 3-2](Third%20Year/3-2/) | CSE 3201/3202, CSE 3203/3204, CSE 3205/3206, CSE 3208, CSE 3209, AIS 3201 |
| [Fourth Year / 4-1](Fourth%20Year/4-1/) | CSE 4101/4102, CSE 4105, CSE 4109/4110, BUS 4101, Vector DB Thesis Resources |

## Highlighted Projects

- **Hotel Management System (CSE 3208):** Full-stack ASP.NET Core (.NET 10) Clean Architecture backend with React/Vite frontend at [HotelManagement](Third%20Year/3-2/Software%20Engineering/HotelManagement/).
- **University Payroll Management System (CSE 3108):** FastAPI, Streamlit, and SQLite application documented in [LAB_REPORT.md](Third%20Year/3-1/Software%20Engineering/LAB_REPORT.md).
- **Vector Database Thesis (CSE 4000):** Proposals, learning summaries, CMU 15-445 resources, and HNSW study guides in [Vector DB Thesis Resources](Fourth%20Year/4-1/Vector%20DB%20Thesis%20Resources/).
- **AI and ML Labs (CSE 3202):** Regression, classification, clustering, ANN, and PyTorch CNN Rock-Paper-Scissors final project in [Artificial Intelligence and ML](Third%20Year/3-2/Artificial%20Intelligence%20and%20ML/).
- **Compiler Design Lexer and Parser Suite (CSE 3204):** Flex and Bison C labs in [Compiler Design](Third%20Year/3-2/Compiler%20Design/).
- **Smart Fish Pond Monitoring System (CSE 3206):** Hardware documentation, implementation guides, and BoM in [IoT Lab](Third%20Year/3-2/IoT%20Lab/).
- **OpenGL / GLUT Graphics Labs and Study Notes (CSE 4101/4102):** C++ rasterization algorithms, Python 2D transforms, and printable study notes in [Computer Graphics](Fourth%20Year/4-1/Computer%20Graphics/).

## Repository Conventions

- Compiled binaries (`.exe`, `.class`), editor metadata (`.vscode/`, `.idea/`, `.cph/`), temp runner files, and Java build outputs (`out/production/`) are excluded via `.gitignore`.
- Large files at or above 50 MiB are tracked using Git LFS (`.gitattributes`).
- Automated commits and pushes use an external backdating script (`update_gitc.py`) that preserves file modification dates and detects renames.
- Official curriculum reference: [CSE_Curriculum.pdf](CSE_Curriculum.pdf).

## Academic Integrity

This repository serves as a personal archive of undergraduate coursework and learning progress. Others may reference materials for study and conceptual understanding, not for direct submission in graded coursework.
