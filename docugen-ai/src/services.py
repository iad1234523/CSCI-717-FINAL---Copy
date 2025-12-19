import os
import time
from abc import ABC, abstractmethod
import google.generativeai as genai
from dotenv import load_dotenv

# Load env variables safely
load_dotenv()

class AIService(ABC):
    """Abstract Base Class defining the contract for AI services."""
    @abstractmethod
    def generate_docstring(self, function_code: str) -> str:
        pass

class MockAIService(AIService):
    """
    Fake AI for TESTING. Deterministic and fast.
    Ensures 'Safety from Bugs' by allowing offline testing.
    """
    def generate_docstring(self, function_code: str) -> str:
        return '"""[MOCK] Automatically generated docstring."""'

class GeminiService(AIService):
    """Real implementation using Google Gemini."""
    
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')

    def generate_docstring(self, function_code: str) -> str:
        """
        Generates docstring with defensive error handling (retries).
        """
        prompt = (
            f"Generate a Python docstring (PEP 257) for this function. "
            f"Return ONLY the docstring, including triple quotes. "
            f"Do not include markdown or explanations.\n\n{function_code}"
        )
        
        # Retry logic for rate limits
        for attempt in range(3):
            try:
                response = self.model.generate_content(prompt)
                return response.text.strip()
            except Exception as e:
                if "Quota exceeded" in str(e) or "429" in str(e):
                    if attempt < 2:
                        time.sleep(10)  # Wait 10 seconds before retrying
                        continue
                # Fail safely if not a quota error or after retries
                return f'"""Error generating docstring: {str(e)}"""'
        return '"""Error: Quota exceeded after retries."""'
