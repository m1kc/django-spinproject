from pathlib import Path
import shutil
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from django_spinproject.modules.srta import SRTAModule


class CleanScriptTests(unittest.TestCase):
	def test_upgrade_from_v6(self):
		project = SimpleNamespace(config=SimpleNamespace(main='example'))
		with tempfile.TemporaryDirectory() as directory, patch.object(SRTAModule, 'files_dir', directory):
			script = Path(directory) / 'x-clean'
			previous = SRTAModule.environments[5].get_template('x-clean').render()
			script.write_bytes(previous.encode())
			SRTAModule._upgrade_step(6, project)
			self.assertNotIn('.pytest_cache', previous)
			self.assertIn('.pytest_cache', script.read_text())

	@unittest.skipUnless(shutil.which('sh') and shutil.which('find'), 'requires sh and find')
	def test_cleans_only_cache_directories(self):
		script = SRTAModule.environments[-1].get_template('x-clean').render()
		with tempfile.TemporaryDirectory() as directory:
			root = Path(directory)
			caches = [root / '.pytest_cache', root / 'nested project' / '.pytest_cache', root / '__pycache__']
			for cache in caches:
				cache.mkdir(parents=True)
				(cache / 'data').touch()
			keep = root / 'nested project' / '.pytest_cache_backup'
			keep.touch()

			subprocess.run(['sh', '-c', script], cwd=root, capture_output=True, check=True)

			for cache in caches:
				self.assertFalse(cache.exists(), cache)
			self.assertTrue(keep.exists())
