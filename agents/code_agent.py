"""
Code Agent — Python REPL Specialist
Author: Adham Aboulkheir
"""
import io
import sys
import traceback
from dataclasses import dataclass
from typing import Optional


@dataclass
class CodeExecutionResult:
    code: str
    stdout: str
    stderr: str
    success: bool
    return_value: Optional[str] = None


class SafePythonREPL:
    """
    Safe Python code execution environment.
    Restricts dangerous operations.
    """
    
    BLOCKED_IMPORTS = {"os", "subprocess", "sys", "shutil", "socket"}
    
    def __init__(self, timeout: int = 30):
        self.timeout = timeout
        def safe_import(name, globals=None, locals=None, fromlist=(), level=0):
            root = name.split(".", 1)[0]
            if root not in {"numpy", "pandas"}:
                raise ImportError(f"Import of '{name}' is not allowed")
            return __import__(name, globals, locals, fromlist, level)

        self.globals = {
            "__builtins__": {
                k: v for k, v in __builtins__.items()
                if k not in ["exec", "eval", "compile", "__import__", "open"]
            } if isinstance(__builtins__, dict) else {"__import__": safe_import},
            "print": print,
            "range": range,
            "len": len,
            "sum": sum,
            "min": min,
            "max": max,
            "abs": abs,
            "round": round,
            "list": list,
            "dict": dict,
            "set": set,
            "tuple": tuple,
            "str": str,
            "int": int,
            "float": float,
            "bool": bool,
        }
        self.globals["__builtins__"]["__import__"] = safe_import
        
        # Pre-import safe scientific libraries
        try:
            import numpy as np
            import pandas as pd
            self.globals["np"] = np
            self.globals["pd"] = pd
        except ImportError:
            pass
    
    def execute(self, code: str) -> CodeExecutionResult:
        """Execute Python code safely."""
        # Check for blocked imports
        for blocked in self.BLOCKED_IMPORTS:
            if f"import {blocked}" in code or f"from {blocked}" in code:
                return CodeExecutionResult(
                    code=code, stdout="", 
                    stderr=f"Import of '{blocked}' is not allowed for security reasons.",
                    success=False
                )
        
        # Capture stdout
        old_stdout = sys.stdout
        sys.stdout = buffer = io.StringIO()
        
        try:
            exec(code, self.globals)
            output = buffer.getvalue()
            return CodeExecutionResult(code=code, stdout=output, stderr="", success=True)
        except Exception as e:
            error = traceback.format_exc()
            return CodeExecutionResult(code=code, stdout=buffer.getvalue(),
                                        stderr=error, success=False)
        finally:
            sys.stdout = old_stdout


class CodeAgent:
    """
    Specialist agent for code generation and execution.
    """
    
    def __init__(self, name: str = "code_agent"):
        self.name = name
        self.repl = SafePythonREPL()
        self.execution_history = []
    
    def generate_and_run(self, task: str) -> CodeExecutionResult:
        """Generate code for a task and execute it."""
        # Generate code based on task description
        code = self._generate_code(task)
        result = self.repl.execute(code)
        self.execution_history.append(result)
        return result
    
    def _generate_code(self, task: str) -> str:
        """Generate Python code for a task (rule-based for demo)."""
        task_lower = task.lower()
        
        if "statistics" in task_lower or "analyse" in task_lower or "analysis" in task_lower:
            return """
data = np.random.normal(50, 15, 1000)
print(f"Sample Statistics (n={len(data)}):")
print(f"  Mean:     {data.mean():.3f}")
print(f"  Std:      {data.std():.3f}")
print(f"  Min:      {data.min():.3f}")
print(f"  Max:      {data.max():.3f}")
print(f"  Median:   {np.median(data):.3f}")
print(f"  Skewness: {float(np.mean(((data - data.mean())/data.std())**3)):.3f}")
"""
        elif "sort" in task_lower or "list" in task_lower:
            return """
data = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {data}")
sorted_data = sorted(data)
print(f"Sorted:   {sorted_data}")
print(f"Reversed: {sorted_data[::-1]}")
"""
        elif "fibonacci" in task_lower:
            return """
def fibonacci(n):
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

print("Fibonacci sequence (first 15):")
print(fibonacci(15))
"""
        else:
            return f"""
print("Task: {task[:60]}")
print("Code execution successful.")
result = sum(range(1, 101))
print(f"Demo computation: sum(1..100) = {{result}}")
"""
    
    def run_code(self, code: str) -> CodeExecutionResult:
        """Execute provided code directly."""
        result = self.repl.execute(code)
        self.execution_history.append(result)
        return result


if __name__ == "__main__":
    print("Code Agent Demo")
    agent = CodeAgent()
    
    tasks = [
        "Analyse a sample dataset and compute statistics",
        "Sort a list of numbers",
        "Compute Fibonacci sequence",
    ]
    
    for task in tasks:
        print(f"\nTask: {task}")
        result = agent.generate_and_run(task)
        if result.success:
            print(f"Output: {result.stdout.strip()}")
        else:
            print(f"Error: {result.stderr[:100]}")
