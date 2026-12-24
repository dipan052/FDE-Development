# Terminal Basics --- Revision Notes (macOS)

A beginner-friendly revision guide covering everything learned so far.

## 1. What is a terminal?

A **terminal** is an application where you type commands to interact
with your computer.

-   **GUI (Graphical User Interface):** You interact using windows,
    icons, menus and a mouse.
-   **CLI (Command Line Interface):** You interact by typing commands.
-   **Shell:** The program that reads and interprets commands typed into
    the terminal.
-   **Directory:** Another name for a folder.
-   **Path:** The location of a file or folder.

On macOS, open Terminal with **Command + Space**, search for `Terminal`,
and press Enter.

A prompt may look something like:

``` text
(base) dipan@MacBookAir ~ %
```

The exact appearance varies. The `%` is the shell prompt; you normally
type commands after it, not the `%` itself.

## 2. Find your current location --- `pwd`

``` bash
pwd
```

`pwd` means **Print Working Directory**. It displays the directory you
are currently in.

Example output:

``` text
/Users/dipan
```

## 3. List files and folders --- `ls`

``` bash
ls
```

Lists the files and folders in the current directory.

For more details:

``` bash
ls -l
```

This shows information such as permissions, ownership, file size and
modification date.

## 4. Move between directories --- `cd`

`cd` means **Change Directory**.

Enter a folder:

``` bash
cd Desktop
```

Go up one directory to the parent:

``` bash
cd ..
```

Go directly to your home directory:

``` bash
cd ~
```

Useful path symbols:

-   `~` means your home directory (for example, `/Users/dipan`).
-   `.` means the current directory.
-   `..` means the parent directory.
-   `/` separates directory names in a path.

## 5. Create a directory --- `mkdir`

`mkdir` means **Make Directory**.

``` bash
mkdir terminal_practice
```

Creates a folder named `terminal_practice` in the current directory.

To create it on your Desktop:

``` bash
cd ~/Desktop
mkdir terminal_practice
```

Check that it exists:

``` bash
ls
```

## 6. Create an empty file --- `touch`

``` bash
touch notes.txt
```

Creates an empty file named `notes.txt` if it does not already exist.

Examples of common file extensions:

  Extension   Common use
  ----------- --------------------
  `.txt`      Plain text
  `.py`       Python source file
  `.c`        C source file
  `.cpp`      C++ source file
  `.html`     HTML document
  `.json`     JSON data

`touch` creates the file; it does not write code or text into it.

## 7. Copy a file --- `cp`

General syntax:

``` bash
cp source destination
```

Example:

``` bash
cp notes.txt notes_backup.txt
```

This creates `notes_backup.txt` as a copy of `notes.txt`.

Copy a file into an existing folder:

``` bash
cp notes.txt backups/
```

**Safety:** `cp` can overwrite an existing destination file. Check the
destination first. On macOS, `cp -i` asks before overwriting:

``` bash
cp -i notes.txt notes_backup.txt
```

## 8. Delete a file --- `rm`

``` bash
rm notes_backup.txt
```

`rm` removes the named file.

> **Destructive warning:** Terminal deletion with `rm` generally does
> not move the file to the Mac's Trash. Recovery may be difficult or
> impossible. Before running it, check your current directory with `pwd`
> and verify the exact filename with `ls`.

Avoid wildcards such as `*` while learning. Never run a deletion command
on a path you have not checked.

## 9. Delete an empty directory --- `rmdir`

``` bash
rmdir empty_folder
```

`rmdir` removes a directory only if it is empty.

For directories containing files, `rm -r` can recursively delete the
directory and its contents:

``` bash
rm -r folder_name
```

> **Strong destructive warning:** `rm -r` can remove many files and
> folders. `rm -rf` additionally forces deletion and suppresses
> confirmation prompts. Do not use `rm -rf` casually, and do not
> experiment with it while learning.

## 10. Move or rename files and folders --- `mv`

`mv` has two common uses.

### Rename a file

``` bash
mv old_name.txt new_name.txt
```

Example:

``` bash
mv notes.txt study_notes.txt
```

### Rename a folder

``` bash
mv backups my_backups
```

### Move a file into another folder

``` bash
mv notes.txt backups/
```

The destination folder must already exist. If it does not, the command
may fail with a "No such file or directory" error.

**Difference between `cp` and `mv`:**

-   `cp` makes a copy and leaves the original in place.
-   `mv` moves the original to a new location, or renames it.

**Safety:** `mv` can overwrite an existing destination in some
situations. Use the interactive option to be prompted before
overwriting:

``` bash
mv -i old_name.txt new_name.txt
```

## 11. Write text into a file --- `echo` and `>`

Example:

``` bash
echo "Hello! I am learning terminal commands." > introduction.txt
```

-   `echo` prints the text.
-   `>` redirects the output into the file.

> **Overwrite warning:** A single `>` replaces the file's existing
> contents. If the file already contains text, that text is lost.

To append text to the end of a file instead, use `>>`:

``` bash
echo "This is another line." >> introduction.txt
```

`>>` adds to the file rather than replacing its existing contents.

## 12. Read a file --- `cat`

``` bash
cat introduction.txt
```

Displays the contents of the file in the terminal.

`cat` is short for **concatenate**, but it is commonly used to print
file contents.

## 13. Absolute paths and relative paths

A **path** tells the terminal where something is located.

### Absolute path

An absolute path gives the full location, starting from `/`.

Example:

``` text
/Users/dipan/Desktop/terminal_practice/introduction.txt
```

You can use it from any current directory:

``` bash
cat ~/Desktop/terminal_practice/introduction.txt
```

Here, `~` is shorthand for your home directory.

### Relative path

A relative path describes a location from your current directory.

Suppose the folder structure is:

``` text
terminal_practice/
├── app.py
├── introduction.txt
└── backups/
    └── notes.txt
```

If your current directory is `terminal_practice`, use:

``` bash
cat introduction.txt
```

If your current directory is `backups`, use:

``` bash
cat ../introduction.txt
```

The `..` means "go to the parent directory", so this goes up from
`backups` to `terminal_practice` and then accesses `introduction.txt`.

## 14. Quick command reference

  Command                     What it does
  --------------------------- ------------------------------------------
  `pwd`                       Shows the current directory
  `ls`                        Lists files and folders
  `ls -l`                     Lists files with extra details
  `cd folder`                 Enters a folder
  `cd ..`                     Goes up one directory
  `cd ~`                      Goes to the home directory
  `mkdir name`                Creates a directory
  `touch file.txt`            Creates an empty file
  `cp source destination`     Copies a file
  `mv source destination`     Moves or renames a file/folder
  `rm file.txt`               Deletes a file
  `rmdir folder`              Deletes an empty directory
  `echo "text" > file.txt`    Writes text, replacing existing contents
  `echo "text" >> file.txt`   Appends text to a file
  `cat file.txt`              Displays file contents

## 15. A safe practice session

These commands create and manipulate practice files inside a dedicated
folder on your Desktop.

``` bash
# Go to the Desktop
cd ~/Desktop

# Create a practice folder
mkdir terminal_practice

# Enter the folder
cd terminal_practice

# Confirm your location and list its contents
pwd
ls

# Create two empty files
touch notes.txt
touch main.py

# Write text into notes.txt
echo "I am learning terminal commands." > notes.txt

# Read the file
cat notes.txt

# Copy the text file
cp notes.txt notes_backup.txt

# Create a folder for backups
mkdir backups

# Move the backup into that folder
mv notes_backup.txt backups/

# Rename main.py
mv main.py app.py

# Inspect the result
ls
ls backups
```

The practice session above does not delete anything. To practise
deletion, first inspect the exact file and location, then remove only a
disposable test file you intentionally created.

## 16. Safety checklist before destructive commands

Before using `rm`, `rm -r`, `mv` or a command that overwrites file
contents:

1.  Run `pwd` to confirm where you are.
2.  Run `ls` to inspect the relevant files and folders.
3.  Check the exact spelling of the target name and destination.
4.  Understand whether the command deletes, moves, or overwrites data.
5.  If you are unsure, stop and ask before pressing Enter.

**Golden rule:** Never run a command you do not understand, especially
when it can delete or overwrite files.
