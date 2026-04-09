# YAML Studio
## YAML Studio is a lightweight desktop application built with Python + Tkinter for editing and validating YAML files. It provides syntax highlighting, line numbering, theme switching, and schema validation to make working with YAML more intuitive.

## Features
Syntax highlighting for keys, values, and comments.
Line numbers displayed alongside the editor.
Validation using PyYAML with structural checks (only mappings/lists are accepted).
Themes: switch between light and dark mode.
File operations: open, save, and close YAML files.
Keyboard shortcuts:
`Ctrl+O` → Open file
`Ctrl+S` → Save file
`Ctrl+W` → Close file
`Ctrl+Shift+V` → Validate YAML
`Ctrl+T` → Toggle theme

## Usage
Launch YAML Studio (`python dist/app.py` or the built executable).
Open a `.yaml` or `.yml` file via the File → Open menu.
Edit content in the editor with syntax highlighting.
Validate the file via Tools → Validate YAML or `Ctrl+Shift+V`.
Save changes with File → Save.

## Development
Fork the repository.
Create a feature branch.
Make changes and add tests if needed.
Submit a pull request.

## License
This project is licensed under the MIT License. See LICENSE for details.
