import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GREGC = ROOT / "bin" / "gregc"

def run(*args):
    return subprocess.run([str(GREGC), *args], cwd=ROOT, text=True, capture_output=True)

def test_door_check_succeeds():
    result = run("examples/door.greg", "--check")
    assert result.returncode == 0
    assert "Build succeeded" in result.stdout

def test_scuba_emits_truth_ir():
    result = run("examples/scuba.greg", "--ir")
    assert result.returncode == 0
    assert '"domain": "Scuba"' in result.stdout
    assert '"LightTruth"' in result.stdout

def test_snow_warns_about_glare():
    result = run("examples/snow.greg", "--check")
    assert result.returncode == 0
    assert "high snow glare" in result.stdout
