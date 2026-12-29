import questionary
import rich
from rich.panel import Panel
from rich.table import Table
from db import (
    create_book,
    create_book_table,
    create_learning,
    create_learnings,
    search_all_book,
    search_one_book,
    search_all_learning,
    search_one_book_learnings,
    delete_book,
    delete_learning,
)

PAGE_SIZE = 5

create_book_table()
create_learnings()

screen = "home"
selected_book_id = None
book_offset = 0
search_query = None


def _prompt_int(message, allow_empty=False, default=None):
    while True:
        raw = questionary.text(message).ask()
        if raw is None:
            return None
        raw = raw.strip()
        if raw == "" and allow_empty:
            return default
        try:
            value = int(raw)
            if value < 0:
                rich.print("[yellow]Enter a non-negative number.[/yellow]")
                continue
            return value
        except ValueError:
            rich.print("[yellow]Please enter a valid number.[/yellow]")


def _render_books_table(books, offset, query):
    title = f'Books (matching "{query}")' if query else "Books"
    table = Table(title=title)
    table.add_column("#", style="cyan", justify="right")
    table.add_column("ID", style="dim", justify="right")
    table.add_column("Title", style="bold")
    table.add_column("Author")
    table.add_column("Genre")
    table.add_column("Pages", justify="right")

    for idx, row in enumerate(books, start=offset + 1):
        book_id, book_title, total_pages, author, genre = row[:5]
        table.add_row(
            str(idx),
            str(book_id),
            str(book_title),
            str(author or "-"),
            str(genre or "-"),
            str(total_pages if total_pages is not None else "-"),
        )
    rich.print(table)


def _fetch_books(query):
    if query:
        return search_one_book(query)
    return search_all_book()


try:
    while True:
        if screen == "home":
            rich.print(Panel("[bold cyan]Reading & Learning Log[/bold cyan]", expand=False))
            user_choice = questionary.select(
                "What would you like to do?",
                choices=[
                    "Go to my books",
                    "Go to my learnings",
                    "Exit",
                ],
            ).ask()

            if user_choice is None or user_choice == "Exit":
                screen = "exit"
            elif user_choice == "Go to my books":
                screen = "books_menu"
            elif user_choice == "Go to my learnings":
                screen = "learnings_menu"

        elif screen == "books_menu":
            user_book_choice = questionary.select(
                "What would you like to do with your books?",
                choices=[
                    "Create new book",
                    "View all of my books",
                    "Back to home",
                ],
            ).ask()

            if user_book_choice is None or user_book_choice == "Back to home":
                screen = "home"
            elif user_book_choice == "Create new book":
                answers = questionary.form(
                    title=questionary.text(
                        "What is the title of our new adventure?",
                        validate=lambda v: True if v.strip() else "Title cannot be empty.",
                    ),
                    pages=questionary.text(
                        "Number of pages in this new book?",
                        validate=lambda v: True if v.strip().isdigit() else "Enter a valid number.",
                    ),
                    author=questionary.text("Author (optional):"),
                    genre=questionary.text("Genre (optional):"),
                ).ask()

                if not answers:
                    continue

                title = answers["title"].strip()
                total_pages = int(answers["pages"].strip())
                author = answers["author"].strip() or "Unknown"
                genre = answers["genre"].strip() or "General"

                create_book(title, total_pages, author, genre)
                matches = search_one_book(title)
                if matches:
                    selected_book_id = matches[-1][0]
                    screen = "book_detail"
                else:
                    book_offset = 0
                    search_query = None
                    screen = "books_browse"

            elif user_book_choice == "View all of my books":
                book_offset = 0
                search_query = None
                screen = "books_browse"

        elif screen == "books_browse":
            all_books = _fetch_books(search_query)
            total = len(all_books)

            if book_offset >= total and total > 0:
                book_offset = max(0, ((total - 1) // PAGE_SIZE) * PAGE_SIZE)

            page_books = all_books[book_offset : book_offset + PAGE_SIZE]

            if page_books:
                _render_books_table(page_books, book_offset, search_query)
            else:
                rich.print("[yellow]No books found for this view.[/yellow]")

            choices = []
            for row in page_books:
                book_id, book_title = row[0], row[1]
                choices.append(questionary.Choice(title=f"[{book_id}] {book_title}", value=("open", book_id)))

            if book_offset + PAGE_SIZE < total:
                choices.append(questionary.Choice(title="Load next 5", value=("next", None)))
            if search_query:
                choices.append(questionary.Choice(title="Clear search (show all)", value=("clear", None)))
            choices.append(questionary.Choice(title="Search by title", value=("search", None)))
            choices.append(questionary.Choice(title="Back", value=("back", None)))

            picked = questionary.select("Select a book or action:", choices=choices).ask()
            if picked is None:
                screen = "books_menu"
                continue

            action, payload = picked
            if action == "open":
                selected_book_id = payload
                screen = "book_detail"
            elif action == "next":
                book_offset += PAGE_SIZE
            elif action == "clear":
                search_query = None
                book_offset = 0
            elif action == "search":
                q = questionary.text("Search book title:").ask()
                if q is not None:
                    search_query = q.strip() or None
                    book_offset = 0
            elif action == "back":
                screen = "books_menu"

        elif screen == "book_detail":
            all_books = search_all_book()
            book_row = next((r for r in all_books if r[0] == selected_book_id), None)

            if not book_row:
                rich.print("[red]Book not found.[/red]")
                selected_book_id = None
                screen = "books_browse"
                continue

            book_id, book_title, total_pages, author, genre = book_row[:5]
            rich.print(
                Panel(
                    f"[bold]{book_title}[/bold]\n"
                    f"ID: {book_id} | Author: {author or '-'} | Genre: {genre or '-'} | Pages: {total_pages}",
                    title="Book Details",
                    expand=False,
                )
            )

            action = questionary.select(
                "Book actions:",
                choices=[
                    "Add a new learning",
                    "View learnings for this book",
                    "Delete book",
                    "Back to books",
                ],
            ).ask()

            if action is None or action == "Back to books":
                screen = "books_browse"
            elif action == "Add a new learning":
                desc = questionary.text(
                    "Learning description:",
                    validate=lambda v: True if v.strip() else "Description is required.",
                ).ask()
                if desc is None:
                    continue
                title = questionary.text("Learning title (optional):").ask()
                if title is None:
                    continue
                page = _prompt_int("Page number (optional, default 0):", allow_empty=True, default=0)
                if page is None:
                    continue

                create_learning(
                    book_id,
                    desc.strip(),
                    title.strip() or "No Title",
                    page,
                )
                rich.print("[green]Learning saved.[/green]")
            elif action == "View learnings for this book":
                screen = "book_learnings"
            elif action == "Delete book":
                confirmed = questionary.confirm(
                    f'Delete "{book_title}" and all its learnings?',
                    default=False,
                ).ask()
                if confirmed:
                    delete_book(book_id)
                    selected_book_id = None
                    rich.print("[green]Book deleted.[/green]")
                    screen = "books_browse"

        elif screen == "book_learnings":
            rows = search_one_book_learnings(selected_book_id)
            if not rows:
                rich.print("[yellow]No learnings recorded for this book yet.[/yellow]")
                questionary.press_any_key_to_continue("Press any key to go back...").ask()
                screen = "book_detail"
                continue

            table = Table(title=f"Learnings for Book #{selected_book_id}")
            table.add_column("ID", justify="right")
            table.add_column("Title", style="bold")
            table.add_column("Page", justify="right")
            table.add_column("Description")
            for r in rows:
                learning_id, l_title, l_desc, l_page, _book_id = r[:5]
                table.add_row(str(learning_id), str(l_title), str(l_page), str(l_desc))
            rich.print(table)

            choices = [
                questionary.Choice(title=f"[{r[0]}] {r[1]} (p.{r[3]}) — Delete", value=r[0])
                for r in rows
            ]
            choices.append(questionary.Choice(title="Back to book", value=None))

            target_id = questionary.select("Select a learning to delete:", choices=choices).ask()
            if target_id is None:
                screen = "book_detail"
            elif questionary.confirm(f"Delete learning #{target_id}?", default=False).ask():
                delete_learning(target_id)
                rich.print("[green]Learning deleted.[/green]")

        elif screen == "learnings_menu":
            rows = search_all_learning()
            if not rows:
                rich.print("[yellow]No learnings in the database yet.[/yellow]")
                questionary.press_any_key_to_continue("Press any key to go back...").ask()
                screen = "home"
                continue

            table = Table(title="All Learnings")
            table.add_column("ID", justify="right")
            table.add_column("Book ID", justify="right")
            table.add_column("Title", style="bold")
            table.add_column("Page", justify="right")
            table.add_column("Description")
            for r in rows:
                learning_id, l_title, l_desc, l_page, b_id = r[:5]
                table.add_row(str(learning_id), str(b_id), str(l_title), str(l_page), str(l_desc))
            rich.print(table)

            choices = [
                questionary.Choice(title=f"[{r[0]}] Book #{r[4]} — {r[1]}", value=r[0])
                for r in rows
            ]
            choices.append(questionary.Choice(title="Back to home", value=None))

            target_id = questionary.select("Select a learning to delete:", choices=choices).ask()
            if target_id is None or target_id == "Back to home":
                screen = "home"
            elif questionary.confirm(f"Delete learning #{target_id}?", default=False).ask():
                delete_learning(target_id)
                rich.print("[green]Learning deleted.[/green]")

        elif screen == "exit":
            break

except KeyboardInterrupt:
    rich.print("\n[yellow]Interrupted by user.[/yellow]")
except Exception as err:
    rich.print(f"[red]Unexpected error:[/red] {err}")
finally:
    rich.print("Program ended!")