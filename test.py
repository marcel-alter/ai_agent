import google.genai, inspect, os
print(os.path.dirname(inspect.getfile(google.genai)))


from google import genai
from google.genai import types
from google.genai import Client
import inspect

print(dir(genai))              # top-level names
print(dir(Client))             # methods/attributes on the Client class
print(help(Client))            # docstrings for methods

print(inspect.getsource(Client))   # try to get the source, if it's pure Python

print(dir(types))
print(help(types.Content))
print(help(types.Part))