import os

ENTRY = """THE 1-HOUR CLEANUP FORMULA (Sheets + Excel)
Paste in B2, done:
=SORT(UNIQUE(TRIM(LOWER(FILTER(A2:A1000,A2:A1000<>"")))))
It deletes blanks, trims stray spaces, lowercases, removes duplicates and sorts A-Z in one spill — the hour you used to spend hand-cleaning a pasted list.
EXAMPLE (A -> B spill):
" Ana@Mail.com " -> ana@mail.com
ana@mail.com     -> budi@mail.com
(blank)          -> citra@mail.com
BUDI@mail.com
 citra@mail.com
USE IT WHEN: a form, CRM export or sign-up sheet lands as a messy column and you need the clean unique list now.
ERROR CHECKLIST:
- #SPILL! = clear everything under/right of B2 first.
- Duplicates survive = trailing non-breaking spaces from web paste; wrap: SUBSTITUTE(A2:A1000,CHAR(160)," ") inside FILTER.
- Numbers stay text = add VALUE() around TRIM only if column is truly numeric.
- Range too short = raise 1000 to your last row; never use whole-column A:A, it drags blanks back in."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
