import pytest
from src.core import CodeParser

def test_extract_function_names():
    code = """
def hello():
    pass

def world():
    pass
    """
    funcs = CodeParser.extract_functions(code)
    assert len(funcs) == 2
    assert funcs[0].name == "hello"
    assert funcs[1].name == "world"

def test_identifies_existing_docstring():
    code = """
def documented():
    '''I have docs'''
    pass
    """
    funcs = CodeParser.extract_functions(code)
    assert funcs[0].has_docstring is True
