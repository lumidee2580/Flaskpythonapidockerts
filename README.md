# Dockerts Python Project

A simple, buildable, and modern Python package structured using `pyproject.toml` and the `hatchling` build backend. It includes a beautiful CLI interface built with the `rich` library, detecting whether it's running locally or inside a Docker container.

## Project Structure

```text
dockerts/
├── .gitignore
├── pyproject.toml
├── README.md
├── src/
│   └── dockerts/
│       ├── __init__.py
│       └── main.py
└── tests/
    ├── __init__.py
    └── test_main.py
```

## Local Setup & Installation

To run or build this project locally, we recommend using a Python virtual environment.

1. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install the package in editable mode with test dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -e ".[test]"
   # For running tests, you can also install pytest directly
   pip install pytest
   ```

3. **Run the CLI tool:**
   After installation, the CLI tool is available via the `dockerts` command:
   ```bash
   dockerts
   ```

## Running Tests

To run the test suite, run:
```bash
pytest
```

## Building the Package

To build the source distribution (`sdist`) and wheel (`.whl`) files:

1. **Install the build frontend:**
   ```bash
   pip install build
   ```

2. **Run the build command:**
   ```bash
   python3 -m build
   ```
   This will generate package distributions in the `dist/` directory, which can be installed in other environments or uploaded to a package registry.

## Containerization

You can write a `Dockerfile` to package this application. Here are some tips for your containerization flow:
* Since the project is buildable, you can use a multi-stage Docker build:
  1. Build stage: Create the wheel package (`python3 -m build`).
  2. Runtime stage: Install the generated wheel file from the `dist/` directory using `pip install dist/*.whl` to minimize image size and keep compilation tools out of the final runtime.
* Ensure you configure an entry point or command pointing to the installed `dockerts` executable.
