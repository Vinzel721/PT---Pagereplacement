# That Time I Got Replaced By A Page

A console-based Python program that simulates page replacement algorithms. You enter a reference string and a number of page frames, pick an algorithm from a menu, and the program prints a step-by-step table showing the frame contents, whether each reference was a **HIT** or a **FAULT**, and the final hit/fault totals and ratios.

## Algorithms

| Option | Algorithm | How it picks a victim page |
|--------|-----------|----------------------------|
| 1 | First In, First Out (FIFO) | Replaces the page that has been in memory the longest. |
| 2 | Least Recently Used (LRU) | Replaces the page that has gone unused the longest. |
| 3 | Optimal Replacement | Replaces the page whose next use is farthest in the future (or never used again). |

## Project Structure

```
.
├── Page_Replacement.py   # Main program: menu and program flow
└── Functions.py          # Input handling, table output, and the three algorithms
```

- **`Page_Replacement.py`** shows the main menu, asks for the number of frames and the reference string, then calls the chosen algorithm. The menu loops until you choose Exit.
- **`Functions.py`** holds the logic:
  - `num_frames()` and `reference()` collect and validate input.
  - `fifo()`, `lru()`, and `Optimal()` run the algorithms.
  - `_header()`, `_show()`, and `_summary()` print the results table.

## Requirements

- **Python 3.10 or newer.** The menu uses `match`/`case`, which was added in 3.10.
- No external libraries.

## How to Run

```bash
git clone https://github.com/Vinzel721/PT---Pagereplacement.git
cd PT---Pagereplacement
python Page_Replacement.py
```

## Usage

1. Choose an algorithm from the menu (`1`-`3`), or `4` to exit.
2. Enter the **number of page frames** (1 to 7).
3. Enter the **reference string** as integers separated by spaces, e.g. `7 0 1 2 0 3 0 4 2 3 0 3`.
4. Read the results table. The menu then appears again so you can try another algorithm or input.

## Sample Run

Choosing FIFO with 3 frames and the reference string `7 0 1 2 0 3 0 4 2 3 0 3`:

```
===== First in First Out =====
Ref |  F1 |  F2 |  F3 | Result
-------------------------------
7   |  7  |  -  |  -  | FAULT
0   |  7  |  0  |  -  | FAULT
1   |  7  |  0  |  1  | FAULT
2   |  2  |  0  |  1  | FAULT
0   |  2  |  0  |  1  | HIT
3   |  2  |  3  |  1  | FAULT
0   |  2  |  3  |  0  | FAULT
4   |  4  |  3  |  0  | FAULT
2   |  4  |  2  |  0  | FAULT
3   |  4  |  2  |  3  | FAULT
0   |  0  |  2  |  3  | FAULT
3   |  0  |  2  |  3  | HIT

Final frames  : [0, 2, 3]
Total hits    : 2
Total faults  : 10
Hit ratio     : 2/12 = 16.67%
Fault ratio   : 10/12 = 83.33%
```

How to read the table:

- **HIT**: the page was already in a frame.
- **FAULT**: the page was not in memory and had to be loaded, replacing another page if all frames were full.
- `-` marks an empty frame.

## Input Validation

- The reference string must contain integers separated by spaces. Non-numeric input or a missing separator shows an error and asks again.
- The frame count must be a number from 1 to 7.
- Menu choices outside 1-4 or non-numeric entries are rejected.
# Page Replacement Simulator

A console-based Python program that simulates page replacement algorithms. You enter a reference string and a number of page frames, pick an algorithm from a menu, and the program prints a step-by-step table showing the frame contents, whether each reference was a **HIT** or a **FAULT**, and the final hit/fault totals and ratios.

## Algorithms

| Option | Algorithm | How it picks a victim page |
|--------|-----------|----------------------------|
| 1 | First In, First Out (FIFO) | Replaces the page that has been in memory the longest. |
| 2 | Least Recently Used (LRU) | Replaces the page that has gone unused the longest. |
| 3 | Optimal Replacement | Replaces the page whose next use is farthest in the future (or never used again). |

## Project Structure

```
.
├── Page_Replacement.py   # Main program: menu and program flow
└── Functions.py          # Input handling, table output, and the three algorithms
```

- **`Page_Replacement.py`** shows the main menu, asks for the number of frames and the reference string, then calls the chosen algorithm. The menu loops until you choose Exit.
- **`Functions.py`** holds the logic:
  - `num_frames()` and `reference()` collect and validate input.
  - `fifo()`, `lru()`, and `Optimal()` run the algorithms.
  - `_header()`, `_show()`, and `_summary()` print the results table.

## Requirements

- **Python 3.10 or newer.** The menu uses `match`/`case`, which was added in 3.10.
- No external libraries.

## How to Run

```bash
git clone https://github.com/Vinzel721/PT---Pagereplacement.git
cd PT---Pagereplacement
python Page_Replacement.py
```

## Usage

1. Choose an algorithm from the menu (`1`-`3`), or `4` to exit.
2. Enter the **number of page frames** (1 to 7).
3. Enter the **reference string** as integers separated by spaces, e.g. `7 0 1 2 0 3 0 4 2 3 0 3`.
4. Read the results table. The menu then appears again so you can try another algorithm or input.

## Sample Run

Choosing FIFO with 3 frames and the reference string `7 0 1 2 0 3 0 4 2 3 0 3`:

```
===== First in First Out =====
Ref |  F1 |  F2 |  F3 | Result
-------------------------------
7   |  7  |  -  |  -  | FAULT
0   |  7  |  0  |  -  | FAULT
1   |  7  |  0  |  1  | FAULT
2   |  2  |  0  |  1  | FAULT
0   |  2  |  0  |  1  | HIT
3   |  2  |  3  |  1  | FAULT
0   |  2  |  3  |  0  | FAULT
4   |  4  |  3  |  0  | FAULT
2   |  4  |  2  |  0  | FAULT
3   |  4  |  2  |  3  | FAULT
0   |  0  |  2  |  3  | FAULT
3   |  0  |  2  |  3  | HIT

Final frames  : [0, 2, 3]
Total hits    : 2
Total faults  : 10
Hit ratio     : 2/12 = 16.67%
Fault ratio   : 10/12 = 83.33%
```

How to read the table:

- **HIT**: the page was already in a frame.
- **FAULT**: the page was not in memory and had to be loaded, replacing another page if all frames were full.
- `-` marks an empty frame.

## Input Validation

- The reference string must contain integers separated by spaces. Non-numeric input or a missing separator shows an error and asks again.
- The frame count must be a number from 1 to 7.
- Menu choices outside 1-4 or non-numeric entries are rejected.
# Page Replacement Simulator

A console-based Python program that simulates page replacement algorithms. You enter a reference string and a number of page frames, pick an algorithm from a menu, and the program prints a step-by-step table showing the frame contents, whether each reference was a **HIT** or a **FAULT**, and the final hit/fault totals and ratios.

## Algorithms

| Option | Algorithm | How it picks a victim page |
|--------|-----------|----------------------------|
| 1 | First In, First Out (FIFO) | Replaces the page that has been in memory the longest. |
| 2 | Least Recently Used (LRU) | Replaces the page that has gone unused the longest. |
| 3 | Optimal Replacement | Replaces the page whose next use is farthest in the future (or never used again). |

## Project Structure

```
.
├── Page_Replacement.py   # Main program: menu and program flow
└── Functions.py          # Input handling, table output, and the three algorithms
```

- **`Page_Replacement.py`** shows the main menu, asks for the number of frames and the reference string, then calls the chosen algorithm. The menu loops until you choose Exit.
- **`Functions.py`** holds the logic:
  - `num_frames()` and `reference()` collect and validate input.
  - `fifo()`, `lru()`, and `Optimal()` run the algorithms.
  - `_header()`, `_show()`, and `_summary()` print the results table.

## Requirements

- **Python 3.10 or newer.** The menu uses `match`/`case`, which was added in 3.10.
- No external libraries.

## How to Run

```bash
git clone https://github.com/Vinzel721/PT---Pagereplacement.git
cd PT---Pagereplacement
python Page_Replacement.py
```

## Usage

1. Choose an algorithm from the menu (`1`-`3`), or `4` to exit.
2. Enter the **number of page frames** (1 to 7).
3. Enter the **reference string** as integers separated by spaces, e.g. `7 0 1 2 0 3 0 4 2 3 0 3`.
4. Read the results table. The menu then appears again so you can try another algorithm or input.

## Sample Run

Choosing FIFO with 3 frames and the reference string `7 0 1 2 0 3 0 4 2 3 0 3`:

```
===== First in First Out =====
Ref |  F1 |  F2 |  F3 | Result
-------------------------------
7   |  7  |  -  |  -  | FAULT
0   |  7  |  0  |  -  | FAULT
1   |  7  |  0  |  1  | FAULT
2   |  2  |  0  |  1  | FAULT
0   |  2  |  0  |  1  | HIT
3   |  2  |  3  |  1  | FAULT
0   |  2  |  3  |  0  | FAULT
4   |  4  |  3  |  0  | FAULT
2   |  4  |  2  |  0  | FAULT
3   |  4  |  2  |  3  | FAULT
0   |  0  |  2  |  3  | FAULT
3   |  0  |  2  |  3  | HIT

Final frames  : [0, 2, 3]
Total hits    : 2
Total faults  : 10
Hit ratio     : 2/12 = 16.67%
Fault ratio   : 10/12 = 83.33%
```

How to read the table:

- **HIT**: the page was already in a frame.
- **FAULT**: the page was not in memory and had to be loaded, replacing another page if all frames were full.
- `-` marks an empty frame.

## Input Validation

- The reference string must contain integers separated by spaces. Non-numeric input or a missing separator shows an error and asks again.
- The frame count must be a number from 1 to 7.
- Menu choices outside 1-4 or non-numeric entries are rejected.
