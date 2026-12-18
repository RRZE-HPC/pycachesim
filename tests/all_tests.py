#!/usr/bin/env python
import unittest
import sys

# Tests run against the *installed* cachesim (sys.path[0] is tests/), not the source tree.
# Install the working tree first, e.g. `pip install -e .`, to test local changes.
import cachesim
print("Testing cachesim {} from {}".format(cachesim.__version__, cachesim.__file__),
      file=sys.stderr)

suite = unittest.TestLoader().loadTestsFromNames(
    [
        'test',
    ]
)

testresult = unittest.TextTestRunner(verbosity=1).run(suite)
sys.exit(0 if testresult.wasSuccessful() else 1)
