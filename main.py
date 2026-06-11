import argparse
from rich.console import Console
from rich.table import Table
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_handler import save_data, load_data

console = Console()

def cmd_add_user(args):
    users = load_data("users.json")
    if any(u['email'] == args.email for u in users):
        console.print(f"[bold red]Error:[/bold red] User with email {args.email} already exists.")
        return
    new_user = User(args.name, args.email)
    users.append(new_user.to_dict())
    save_data("users.json", users)
    console.print(f"[bold green]Success:[/bold green] User '{args.name}' added.")

def cmd_list_users(args):
    users = load_data("users.json")
    table = Table(title="System Users")
    table.add_column("Name", style="cyan")
    table.add_column("Email", style="magenta")
    for u in users:
        table.add_row(u['name'], u['email'])
    console.print(table)

def main():
    parser = argparse.ArgumentParser(description="Professional Project Management CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add User Subcommand
    add_user = subparsers.add_parser("add-user", help="Register a new user")
    add_user.add_argument("--name", required=True, help="User full name")
    add_user.add_argument("--email", required=True, help="Unique email address")
    add_user.set_defaults(func=cmd_add_user)

    # List Users Subcommand
    subparsers.add_parser("list-users", help="View all registered users").set_defaults(func=cmd_list_users)

    args = parser.parse_args()
    try:
        args.func(args)
    except Exception as e:
        console.print(f"[bold red]Application Error:[/bold red] {e}")

if __name__ == "__main__":
    main()