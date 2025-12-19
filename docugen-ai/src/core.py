import ast
from dataclasses import dataclass
from typing import Optional

@dataclass
class FunctionInfo:
    """Immutable data carrier for function details."""
    name: str
    code: str
    line_number: int
    has_docstring: bool

class CodeParser:
    """Parses Python source code using AST to find functions."""
    
    @staticmethod
    def extract_functions(source_code: str) -> list[FunctionInfo]:
        """
        Parses source code and returns a list of FunctionInfo objects.
        Returns empty list if syntax is invalid (Safety from Bugs).
        """
        results = []
        try:
            tree = ast.parse(source_code)
        except SyntaxError:
            # Defensive coding: Handle invalid python files gracefully
            return []

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Check if it already has a docstring
                has_doc = (ast.get_docstring(node) is not None)
                
                # Reconstruct source for just this function (simplified for prototype)
                # In strict implementation, we might slice the file lines.
                results.append(FunctionInfo(
                    name=node.name,
                    code=ast.unparse(node), # Requires Python 3.9+
                    line_number=node.lineno,
                    has_docstring=has_doc
                ))
        return results
