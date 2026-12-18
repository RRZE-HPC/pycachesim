"""Cache simulation module."""
from __future__ import absolute_import

from .cache import *

__version__ = '0.3.2'

# To release to PyPI (done by .github/workflows/test-n-publish.yml):
# 1. Increment __version__
# 2. Commit and push to RRZE-HPC/pycachesim's master branch; wait for CI to pass
# 3. Tag the commit with 'v{}'.format(__version__) (`git tag vX.Y.Z`)
# 4. Push the tag (`git push origin vX.Y.Z`); CI checks that the tag matches
#    __version__, builds the sdist, and uploads it to PyPI
