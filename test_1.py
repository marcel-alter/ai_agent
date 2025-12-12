import os
import time
import tempfile
import subprocess

class MyContextManager:
    def __enter__(self):
        pass
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

obj = MyContextManager()
print(hasattr(subprocess.run, '__enter__'))
print(f"__exit__ in obj.__dict__: {'__exit__' in dir(obj)}")