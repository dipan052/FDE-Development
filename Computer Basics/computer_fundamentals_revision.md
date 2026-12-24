# Computer Fundamentals --- Revision Notes

## Processor (CPU), Memory (RAM), and Storage (SSD)

These notes revise what happens inside a computer when you open an
application.

------------------------------------------------------------------------

## 1. Storage --- Where applications and files are kept

**Storage** keeps your applications and files even when the computer is
switched off.

Examples of things stored on your SSD:

-   Installed applications, such as Google Chrome, Spotify, and VS Code
-   Photos, videos, and documents
-   Operating-system files

### SSD

**SSD** stands for **Solid State Drive**. It is a storage device that
saves data electronically and retrieves it quickly.

**Everyday analogy:** Storage is like a cupboard. You keep books and
belongings there, and they remain there when you leave the room.

**Remember:** Switching off your computer does not normally erase files
saved on the SSD.

------------------------------------------------------------------------

## 2. Memory --- Where active work is held

**RAM** stands for **Random Access Memory**.

RAM temporarily holds the data and instructions that the computer is
actively using. When you open an application, the operating system loads
the necessary parts from storage into RAM.

**Everyday analogy:** RAM is like your study table. You take books out
of the cupboard and place the ones you need on the table while studying.

### Important properties of RAM

-   RAM is temporary working memory.
-   It has limited capacity.
-   Its contents are lost when the computer powers off.
-   It is generally much faster to access than an SSD.

**Remember:** RAM does not necessarily contain the entire application.
It holds the parts and data needed while the application runs.

------------------------------------------------------------------------

## 3. Processor --- The component that executes instructions

**CPU** stands for **Central Processing Unit**. It is commonly called
the processor.

The CPU executes instructions, performs calculations, and carries out
operations requested by programs.

Examples:

-   Executing the instructions needed to open an application
-   Performing calculations
-   Running Python code
-   Processing data for an image filter

**Everyday analogy:** If storage is your cupboard and RAM is your study
table, the CPU is you doing the actual studying and solving.

**Remember:** RAM holds the working data; the CPU executes instructions
using data that it accesses from memory.

------------------------------------------------------------------------

## 4. What happens when you open an application?

Imagine clicking Google Chrome on a MacBook.

1.  **You click Chrome.** You ask the operating system to open the
    application.
2.  **The operating system gets the stored files.** It accesses the
    necessary Chrome files on the SSD.
3.  **The necessary data is loaded into RAM.** RAM holds the active
    parts of the application and its working data.
4.  **The CPU executes instructions.** It performs the operations needed
    to start and run Chrome.
5.  **The application appears on the display.** You can now interact
    with the Chrome window.

### What is an operating system?

An **operating system (OS)** is the main software that manages the
computer's hardware and applications. macOS is the operating system on a
MacBook.

### The three components at a glance

  -----------------------------------------------------------------------
  Component               Main job                Everyday analogy
  ----------------------- ----------------------- -----------------------
  SSD (storage)           Keeps applications and  Cupboard
                          files                   

  RAM (memory)            Holds active working    Study table
                          data                    

  CPU (processor)         Executes instructions   Person studying
                          and performs            
                          calculations            
  -----------------------------------------------------------------------

The sequence above is a simplified explanation. In reality, the CPU,
RAM, SSD, operating system, and other hardware work together
continuously.

------------------------------------------------------------------------

## 5. Why can a computer slow down when many applications are open?

RAM has limited capacity. The operating system and active applications
all need memory.

If the applications need more memory than is readily available, macOS
may use part of the SSD as **swap**.

### What is swap memory?

**Swap** is SSD space that the operating system uses as temporary
backing storage when RAM is under pressure.

An SSD is generally slower than RAM. If the computer has to rely heavily
on swap, performance can decrease.

**Everyday analogy:** Imagine your study table can hold only five books.
If you need a sixth, you may have to put one book back in the cupboard
to make room. Your computer handles memory pressure in a more complex
way, but the analogy gives you the basic idea.

**Important:** Having several applications open does not automatically
make a computer slow. The effect depends on how much memory they need
and what they are doing.

------------------------------------------------------------------------

## 6. Quick revision

-   **SSD:** Stores applications and files for the long term.
-   **RAM:** Temporarily holds the data and instructions currently
    needed.
-   **CPU:** Executes instructions and performs calculations.
-   **Operating system:** Manages hardware and applications.
-   **Swap:** Uses SSD space as backing storage when RAM is under
    pressure.

### One-line memory trick

**SSD stores. RAM holds active work. CPU executes.**

------------------------------------------------------------------------

## 7. Practice questions

Try answering these without looking at the notes.

1.  You install Spotify and shut down your computer. Where does Spotify
    remain saved?
2.  You are watching a YouTube video in Chrome. Which component holds
    the active working data?
3.  You apply a black-and-white filter to a photograph. Which component
    executes the instructions?
4.  What happens, in broad terms, between clicking an application icon
    and seeing the application open?
5.  What is an operating system? Give one example.
6.  What is swap memory, and why can heavy use of it affect performance?
7.  Why does opening many memory-hungry applications sometimes slow down
    a computer?

### Answers for self-check

1.  **SSD (storage).**
2.  **RAM** holds the active working data; the SSD also stores Chrome
    and its files.
3.  **CPU** executes the instructions. Other hardware may also
    participate in image processing.
4.  The operating system responds, obtains the necessary application
    data from storage, loads needed parts into RAM, and the CPU executes
    instructions. The display shows the application.
5.  System software that manages hardware and applications; **macOS** is
    one example.
6.  Swap is SSD space used as temporary backing storage when RAM is
    under pressure. SSD access is generally slower than RAM access.
7.  Available RAM may become insufficient, causing memory pressure and
    potentially heavy use of slower swap storage.

------------------------------------------------------------------------

## 8. What comes next?

The next topic is the CPU's internal working:

-   CPU cores
-   Clock speed
-   Instructions
-   How a processor carries out work

Build on the basic idea: **the CPU executes instructions, while RAM
holds the working data it needs.**
