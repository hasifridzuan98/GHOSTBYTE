# Architecture

CLI and optional Tkinter desktop UI dispatch to Engine, which validates text inputs and selects a registered local module. CLI results can optionally be stored in SQLite. Password input is terminal-only and excluded from storage. No network listener is provided. Active TCP checks are fixed to loopback. File-based modules read user-selected local files. The GUI is a prototype and can block on slow file operations.
