import sys
import argparse
from pathlib import Path
from src.core import CodeParser
from src.services import GeminiService, MockAIService, AIService

def process_file(file_path: Path, ai_service: AIService, dry_run: bool):
    """Reads file, generates docs, and optionally writes them back."""
    
    print(f"Processing {file_path}...")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            source = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    functions = CodeParser.extract_functions(source)
    print(f"Found {len(functions)} functions.")

    # In a real implementation, we would insert the docstring into the file lines.
    # For this prototype, we print to console to demonstrate 'Antigravity' simplicity.
    
    for func in functions:
        if func.has_docstring:
            print(f"  [SKIP] {func.name} already documented.")
            continue
            
        print(f"  [GEN] Generating doc for '{func.name}'...")
        docstring = ai_service.generate_docstring(func.code)
        
        if dry_run:
            print(f"\n--- Proposed Change for {func.name} ---\n{docstring}\n----------------------------------")
        else:
            # TODO: Implementation of file writing (List insertion at func.line_number)
            print("  (Write mode not fully implemented in prototype safety-check)")

def main():
    parser = argparse.ArgumentParser(description="DocuGen-AI: Auto-document your code.")
    parser.add_argument("file", help="Path to python file")
    parser.add_argument("--dry-run", action="store_true", help="Print only, do not modify file")
    parser.add_argument("--mock", action="store_true", help="Use Mock AI (save money/offline)")
    
    args = parser.parse_args()
    
    # Dependency Injection based on flags
    service = MockAIService() if args.mock else GeminiService()
    
    process_file(Path(args.file), service, args.dry_run)

if __name__ == "__main__":
    main()
