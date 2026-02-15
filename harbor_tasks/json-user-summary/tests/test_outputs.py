# Terminal-Bench Canary String
# GUID cd20c108-126d-48e4-9211-be3a159de07b

from pathlib import Path
import json

def test_output_exists():
    """Test that the output file was created"""
    assert Path("/app/output.txt").exists()

def test_output_content():
    """Test that the output content is correct"""
    content = json.loads(Path("/app/output.txt").read_text())
    assert content["total_users"] == 3
    assert content["active_users"] == 2
    assert abs(content["average_age"] - 27.67) < 0.01

