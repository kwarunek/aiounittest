import sys
import warnings

from .case import AsyncTestCase
from .helpers import futurized, run_sync, async_test

__all__ = [
    "AsyncTestCase",
    "futurized",
    "run_sync",
    "async_test"
]

if sys.version_info >= (3, 14):
    warnings.warn(
        'aiounittest is meant for old Python versions, use unittest.IsolatedAsyncioTestCase instead',
        DeprecationWarning,
        stacklevel=2,
    )
