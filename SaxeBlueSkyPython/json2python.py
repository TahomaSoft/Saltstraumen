#!/bin/python

import sys
import json
import tempfile


f_stdin = sys.stdin
f_stdout = sys.stdout
with tempfile.NamedTemporaryFile(mode='wt',delete=False) as f_buffer:
    
    for line in f_stdin:
        f_buffer.write(line)

with open (f_buffer.name) as f_buffer:
    d = json.load(f_buffer)


    f_stdout.write(str(d))


    
