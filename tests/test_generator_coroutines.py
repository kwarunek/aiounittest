import asyncio
import sys
import unittest

import aiounittest


if sys.version_info < (3, 11):

    @asyncio.coroutine
    def add(x, y):
        yield from asyncio.sleep(0.01)
        return x + y

    class TestGeneratorCoroutines(aiounittest.AsyncTestCase):

        @asyncio.coroutine
        def test_yield_from(self):
            ret = yield from add(1, 5)
            self.assertEqual(ret, 6)

        @unittest.expectedFailure
        @asyncio.coroutine
        def test_yield_from_failure(self):
            ret = yield from add(1, 5)
            self.assertEqual(ret, -1)

        @asyncio.coroutine
        def test_futurized(self):
            ret = yield from aiounittest.futurized('value')
            self.assertEqual(ret, 'value')

    class TestGeneratorCoroutinesDecorator(unittest.TestCase):

        @aiounittest.async_test
        @asyncio.coroutine
        def test_yield_from(self):
            ret = yield from add(1, 5)
            self.assertEqual(ret, 6)
