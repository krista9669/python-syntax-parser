import re

def parse_variable(statement):
    pattern = r'^[a-zA-Z_][a-zA-Z0-9_]*\s*=\s*.+$'
    return re.match(pattern, statement)

def parse_if(statement):
    pattern = r'^if\s+.+:$'
    return re.match(pattern, statement)

def parse_for(statement):
    pattern = r'^for\s+[a-zA-Z_][a-zA-Z0-9_]*\s+in\s+range\(.+\):$'
    return re.match(pattern, statement)

def parse_while(statement):
    pattern = r'^while\s+.+:$'
    return re.match(pattern, statement)

def parse_function(statement):
    pattern = r'^def\s+[a-zA-Z_][a-zA-Z0-9_]*\([^)]*\):$'
    return re.match(pattern, statement)