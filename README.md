# Mini Project 4: Time Capsule – Letters to Your Future Self

A menu-driven Python program that stores messages as digital time capsules. A capsule's message is shown only on or after its unlock date.

## Requirements
- Python 3.10 or newer
- No external packages are required

## Run
Open a terminal in this folder and run:

```bash
python time_capsule.py
```

The program loads `capsules.json` from the same folder. If the file does not exist, it starts with an empty collection and creates the file when a capsule is saved.

## Menu
1. Create a capsule (title, message, and unlock date in `DD-MM-YYYY`)
2. View capsule titles, unlock dates, and `Locked` / `Ready` status
3. Open a capsule; a locked capsule shows only the days remaining
4. Show the locked capsule that unlocks next
5. Save and exit

## Implementation notes
- `Capsule` class stores each capsule's title, message, and unlock date.
- A list holds the capsule objects.
- Each capsule is converted to a dictionary for JSON saving/loading.
- Dates are compared with the current system date whenever status or access is checked.
- Empty titles/messages, duplicate titles (case-insensitive), past dates, and invalid date formats are rejected.
- A missing file is handled as an empty collection.
- The saved file preserves the unlock date, so restarting the program does not reset the lock.

## Test checklist
1. Create a capsule with today's date; opening it should show the message.
2. Create a capsule with a future date; opening it should show only the days remaining.
3. Try an invalid date such as `31-02-2027` and a wrong format such as `2027-01-15`.
4. Try an empty title and a duplicate title.
5. Close and reopen the program; confirm the future capsule remains locked.
6. Use option 4 and confirm it identifies the earliest locked capsule without revealing its message.

## Limitation
The lock is enforced by this program only. Anyone who opens `capsules.json` directly can read the messages, so do not store private information.
