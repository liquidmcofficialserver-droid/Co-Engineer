import json

def is_type(data, type, inputs: int = 1, strict_checking=True) -> bool:
    if inputs == 1:
        return isinstance(data, type)

     = []
    for input in data:
        if not isinstance(input, type):
        

def read_json(path: str, indent=2):
    if not 
