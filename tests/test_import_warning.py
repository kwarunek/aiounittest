import subprocess
import sys
import unittest


class TestImportWarning(unittest.TestCase):

    def import_aiounittest(self):
        return subprocess.call([sys.executable, '-W', 'error::DeprecationWarning', '-c', 'import aiounittest'])

    @unittest.skipIf(sys.version_info < (3, 14), 'warning only on Python 3.14+')
    def test_warns_on_new_python(self):
        self.assertNotEqual(self.import_aiounittest(), 0)

    @unittest.skipIf(sys.version_info >= (3, 14), 'no warning before Python 3.14')
    def test_silent_on_old_python(self):
        self.assertEqual(self.import_aiounittest(), 0)
