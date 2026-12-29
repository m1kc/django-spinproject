from .v6 import _CONTENT as _V6_CONTENT, _SYMLINKS as _V6_SYMLINKS


_CONTENT = {
	**_V6_CONTENT,
	'x-clean': r'''#!/bin/sh
set -e
set -x

find . -depth -type d \( -name '__pycache__' -o -name '.pytest_cache' \) -exec rm -rfv '{}' ';'
'''
}
_SYMLINKS = _V6_SYMLINKS.copy()
