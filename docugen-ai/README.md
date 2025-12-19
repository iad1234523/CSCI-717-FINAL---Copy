# DocuGen-AI

**Goal:** Build a robust, bug-safe CLI tool that automatically adds docstrings to Python functions using Google Gemini.

## Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment:
   Copy `.env.example` to `.env` and add your `GEMINI_API_KEY`.

3. Run the tool:
   ```bash
   python src/main.py path/to/your/file.py --dry-run
   ```

## Testing

Run unit tests:
```bash
pytest
```
