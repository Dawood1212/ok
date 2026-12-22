# AI & Automation Starter Lab

A beginner-friendly collection of small Python tools and experiments for learning automation and, later, AI-assisted development.

## Project 1: Safe File Organizer

The first tool helps organize files in a folder into subfolders based on file type.

### Features

- Uses only Python's standard library; no packages to install.
- Shows a preview by default (dry run).
- Moves files only when you pass the `--apply` flag.
- Creates destination folders when needed.
- Avoids overwriting files by choosing a unique destination name.

### Requirements

- Python 3.9 or newer.

### Run

Preview what would happen:

```bash
python file_organizer.py ~/Downloads
```

Actually move the files:

```bash
python file_organizer.py ~/Downloads --apply
```

On Windows, you can use a folder path such as:

```powershell
python file_organizer.py "C:\\Users\\YourName\\Downloads"
```

**Tip:** Try it first on a test folder containing copies of a few files. The default preview mode does not move anything.

## Learning goals

- Practise Python functions, dictionaries, loops, and file paths.
- Learn how to use command-line arguments.
- Make small, understandable improvements and tests.

## Contributing

This is a learning repository. Suggestions, bug reports, documentation improvements, and tested code contributions are welcome. Please describe the problem and the change clearly in your pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
