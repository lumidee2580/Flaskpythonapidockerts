from unittest.mock import patch
from dockerts import __version__
from dockerts.main import is_docker

def test_version():
    assert __version__ == "0.1.0"

@patch('os.path.exists')
def test_is_docker_true(mock_exists):
    # Simulate being inside a Docker container (existence of /.dockerenv)
    mock_exists.return_value = True
    assert is_docker() is True

@patch('os.path.exists')
@patch('builtins.open')
def test_is_docker_false(mock_open, mock_exists):
    # Simulate not being inside a Docker container
    mock_exists.return_value = False
    mock_open.side_effect = OSError
    assert is_docker() is False
