# Numbered Life-Areas File Folder System

A simple, numbered folder system for keeping personal files organized by
area of life. The numbering keeps folders in a fixed, meaningful order in
every file browser, and each area ships with ready-to-use subfolders so
there's never a question of where something goes.

## The structure

```
00 Inbox                     ← everything lands here first, then gets filed
01 Personal
   ├── IDs & Certificates
   ├── Legal Documents
   └── Photos & Memories
02 Finance
   ├── Bank Statements
   ├── Taxes
   ├── Receipts
   ├── Invoices
   └── Investments
03 Health
   ├── Medical Records
   ├── Insurance
   ├── Prescriptions
   └── Fitness
04 Home
   ├── Lease & Mortgage
   ├── Utilities
   ├── Maintenance & Repairs
   └── Appliance Manuals
05 Work
   ├── Contracts
   ├── Payslips
   ├── Projects
   └── Resume & Portfolio
06 Education
   ├── Certificates & Diplomas
   ├── Courses
   └── Notes
07 Travel
   ├── Bookings
   ├── Itineraries
   └── Travel Documents
08 Projects
   ├── Active
   └── Someday
09 Archive                   ← anything finished or no longer active
```

## How to use it

Create the folders (defaults to `~/Documents`):

```bash
python file_folder_system/create_folders.py
```

Create them somewhere else, or preview first:

```bash
python file_folder_system/create_folders.py --root ~/MyFiles
python file_folder_system/create_folders.py --dry-run
```

The script only creates folders — it never moves, renames, or deletes
anything, and folders that already exist are left untouched, so it's safe
to re-run.

## The workflow

1. **Capture**: save every new file to `00 Inbox` — don't decide where it
   goes in the moment.
2. **File**: once a week, empty the inbox into the numbered areas.
3. **Name files consistently**: `YYYY-MM-DD description.ext`
   (e.g. `2026-08-15 dentist invoice.pdf`) so files sort chronologically.
4. **Archive, don't delete**: when a project or document is no longer
   active, move it to `09 Archive` instead of agonizing over deleting it.

## Customizing

Edit the `FOLDER_STRUCTURE` dictionary at the top of
[`create_folders.py`](create_folders.py) to add, rename, or remove areas
and subfolders, then re-run the script.
