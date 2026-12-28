# 📚 Reading & Learning Log (CLI)

A simple, interactive command-line tracker for keeping up with the books I read and the stuff I actually learn from them. Built with Python, SQLite, `questionary`, and `rich`—no boring `press 1, press 2` menus, just arrow keys and clean terminal tables). ✨
# Hand written for practice ;)

> **Note:** This is the **initial version (v0.1)**! Core stuff works end-to-end, and there's plenty more to i would like to add eventually  (like editing books/learnings and tracking read progress).

---

## 🚀 What It Does (Right Now)

- **Books Management:** Add new books (title, pages, author, genre), browse them 5 at a time, search by title, and view details.
- **Learnings Tracker:** Save notes/learnings tied to a specific book, with optional titles and page numbers.
- **View All Learnings:** Browse learnings either per book or across your entire database.
- **Safe Deletes:** Confirmation prompts before deleting anything—and deleting a book automatically wipes its linked learnings (`ON DELETE CASCADE`).
- **Interactive UI:** Navigate everything with arrow keys (`questionary`) and view formatted tables/panels (`rich`).

---

## 🛠️ Tech Stack

- **Python 3**
- **SQLite3** (`Logs.db`) — relational setup with `books` → `learnings` and `PRAGMA foreign_keys = ON`
- **questionary** — arrow-key menus & prompts
- **rich** — tables, panels, and terminal styling

---

## ⚙️ Getting Started

1. **Clone the repo:**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>


2. **install dependencies**
   ```bash
   pip install rich questionary

3. **Run the tool:**
   ```bash
   python3 src/main.py


> Help me get a job dudeeee.......
