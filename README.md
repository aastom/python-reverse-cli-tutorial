
# Python Reverse CLI Tutorial

This repository serves as a guided, incremental tutorial demonstrating how to build a Python Command-Line Interface (CLI) tool. We will start from a simple script and progressively evolve it into a packaged, robust application, introducing best practices and standard tooling along the way.

The goal is to provide a clear learning path, addressing common challenges and decisions encountered when developing Python CLI applications.

## Table of Contents

1.  [Phase 1: Core Functionality & Basic Script](#phase-1-core-functionality--basic-script)
2.  [Phase 2: Basic Packaging & Entry Point (Coming Soon)](#phase-2-basic-packaging--entry-point-coming-soon)
3.  [Phase 3: Robust CLI Parsing (Coming Soon)](#phase-3-robust-cli-parsing-coming-soon)
4.  [Phase 4: Advanced String Handling (Optional - Coming Soon)](#phase-4-advanced-string-handling-optional---coming-soon)
5.  [Phase 5: Testing & Quality Assurance (Optional - Coming Soon)](#phase-5-testing--quality-assurance-optional---coming-soon)

---

## Phase 1: Core Functionality & Basic Script

This is the starting point of our journey: a minimal Python script that reverses a string and interacts with the command line using `sys.argv`.

### Objective

Implement basic string reversal (`[::-1]`) and accept a single argument from the command line using `sys.argv`.

### Why this Phase?

This phase focuses on the absolute basics to provide immediate gratification and a direct link between writing Python code and executing it as a command-line script. It demonstrates how to access arguments passed to a script without any external libraries or complex setup, laying the groundwork for more advanced CLI development.

### Changes in this Phase

We've created a single Python file, `reverse.py`, which contains:
*   A `reverse_string` function using Python's slicing `[::-1]` for simple string reversal.
*   A `main` function that reads the first command-line argument using `sys.argv[1]`, calls `reverse_string`, and prints the output.
*   Basic error handling for when no argument is provided.

### How to Run/Test

1.  **Save the script:** Ensure you have the `reverse.py` file in your current directory.
2.  **Open your terminal/command prompt.**
3.  **Run the script with an argument:**
    ```bash
    python reverse.py "hello"
    ```
    Expected Output:
    ```
    Original: hello
    Reversed: olleh
    ```
4.  **Run with another argument:**
    ```bash
    python reverse.py "PythonIsFun"
    ```
    Expected Output:
    ```
    Original: PythonIsFun
    Reversed: nuFIsnohtyP
    ```
5.  **Run without an argument (to see error handling):**
    ```bash
    python reverse.py
    ```
    Expected Output:
    ```
    Usage: python reverse.py <string_to_reverse>
    ```

### Learning Outcomes for Phase 1

*   Understanding how to write and execute a basic Python script.
*   Learning to use `sys.argv` to access command-line arguments.
*   Implementing a core function (`reverse_string`) and integrating it into a `main` execution block.
*   Basic input validation and user feedback for CLI tools.

---

## What's Next?

In **Phase 2**, we will transform this simple script into a proper, pip-installable Python package with a command-line entry point, introducing you to `pyproject.toml` and basic project structuring. Stay tuned!
