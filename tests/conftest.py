import os
import sys

if sys.version_info < (3, 5):
    # only generator based coroutines exist, skip modules that use async/await syntax
    collect_ignore = [
        name for name in os.listdir(os.path.dirname(__file__))
        if name.startswith('test_') and name != 'test_generator_coroutines.py'
    ]
