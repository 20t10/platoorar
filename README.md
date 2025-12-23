# PrarTool

A simple Python utility for batch extraction of compressed archives (`.zip`, `.rar`, `.7z`).

## Features

- **Batch Extraction**: Automatically extract multiple archive files in a target directory
- **Multi-format Support**: Handles `.zip`, `.rar`, and `.7z` formats
- **Auto-organize**: Each archive is extracted into its own folder (named after the archive file)
- **Error Handling**: Graceful error handling with detailed feedback

## Requirements

- Python 3.12 or higher
- `patool` library (automatically handles extraction using system tools)

## Installation

### Using uv (recommended)

```bash
# Install dependencies
uv sync
```

### Using pip

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install patool
```

## System Dependencies

`patool` relies on external tools to extract archives. Make sure you have the appropriate tools installed:

- **Windows**:
  - 7-Zip (for `.7z`, `.zip`, `.rar`)
  - WinRAR (optional, for `.rar`)
  
- **Linux/Mac**:

  ```bash
  # Ubuntu/Debian
  sudo apt install p7zip-full unrar
  
  # macOS
  brew install p7zip unrar
  ```

## Usage

1. Edit the target path in `main.py`:

```python
# Change this path to your target directory
batch_extract(r"E:\test\newfolder")
```

1. Run the script:

```bash
# Using uv
uv run main.py

# Or using Python directly
python main.py
```

## How It Works

1. The script scans the target directory for supported archive files (`.zip`, `.rar`, `.7z`)
2. For each archive:
   - Creates a folder with the same name as the archive (without extension)
   - Extracts the contents into that folder
   - Reports success or failure

## Example

**Before:**

```
E:\test\newfolder\
├── archive1.zip
├── archive2.rar
└── archive3.7z
```

**After:**

```
E:\test\newfolder\
├── archive1.zip
├── archive1/
│   └── (extracted contents)
├── archive2.rar
├── archive2/
│   └── (extracted contents)
├── archive3.7z
└── archive3/
    └── (extracted contents)
```

## Error Handling

- If a folder with the same name already exists, it will skip creation
- Any extraction errors are caught and reported with details
- The script continues processing remaining archives even if one fails

## Project Structure

```
prartool/
├── .venv/              # Virtual environment (gitignored)
├── main.py             # Main extraction script
├── pyproject.toml      # Project configuration
├── uv.lock            # Dependency lock file
└── README.md          # This file
```

## License

MIT

## Contributing

Feel free to submit issues or pull requests for improvements!

