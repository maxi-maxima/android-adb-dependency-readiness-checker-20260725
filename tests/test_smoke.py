import io, os, runpy, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'android_adb_dependency_readiness_checker.py'
class SmokeTest(unittest.TestCase):
    def test_help_and_example(self):
        import subprocess
        h=subprocess.run([sys.executable,str(SCRIPT),'--help'],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(h.returncode,0,h.stderr)
        r=subprocess.run([sys.executable,str(SCRIPT),'examples/android-workflow.txt'],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertTrue(r.stdout.strip())
if __name__=='__main__': unittest.main()
