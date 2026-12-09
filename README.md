# Grade Calculator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Calculate weighted averages, letter grades and GPA (4.0 scale) for your subjects.

## Features

- Weighted average using subject credits
- Letter grades (A–F) and grade points on a 4.0 scale
- Full per-subject report table
- Pass / below-pass status message
- Add your own scores with `--score Subject:Marks:Credits`

## How to Run

```bash
python3 grade_calculator.py
python3 grade_calculator.py --score Maths:92:3 --score Physics:85:2
```

## Example Output

```
Grade Report
==============================================
Subject             Marks   Grade  Points  Credits
Maths                  92       A     4.0        3
Physics                85       B     3.0        3
Chemistry              78       C     2.0        3
English                88       B     3.0        2
Computer Science       95       A     4.0        2
----------------------------------------------
Weighted average: 87.00%  (B)
GPA (4.0 scale):  3.15
Status: Pass — well done!
```

## Author

**Shabd Vyas** — Junior AI Engineer
