# Baseball Team Manager (Python + SQLite)

Course project (version 4). A command-line app for managing a baseball team's lineup, stored in a SQLite database.

![The app running: header, menu and lineup display](images/app_run.png)
*The app running: header, menu and lineup display*

**Features:** display the lineup with batting averages, add, remove and move players, and edit a player's position or stats. Shows days until the next game.

**Structure**

| File | What it is |
|---|---|
| `ui.py` | Menu and user interface (run this) |
| `objects.py` | Player and lineup classes |
| `db.py` | SQLite database access |
| `db_comments.py` | Commented version of the database code |
| `player_db.sql` | Script that creates and fills the `Player` table |
| `player_db.sqlite` | The database |
| `Project4_Baseball_Team_Manager_v4_SMG.docx` | Sample program output |

**Tools:** Python, SQLite, SQL

**Run:** `python ui.py` from this folder.
