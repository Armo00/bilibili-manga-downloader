"""
Shared pytest fixtures for testing infrastructure
"""
import os
import tempfile
import pytest
from unittest.mock import Mock, patch
import json


@pytest.fixture
def temp_dir():
    """
    Create a temporary directory for tests and clean it up after use
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def mock_requests():
    """
    Mock requests module for HTTP-related tests
    """
    with patch('requests.get') as mock_get, \
         patch('requests.post') as mock_post:
        yield {
            'get': mock_get,
            'post': mock_post
        }


@pytest.fixture
def mock_file_operations():
    """
    Mock file operations like open, os.remove, etc.
    """
    with patch('builtins.open') as mock_open, \
         patch('os.remove') as mock_remove, \
         patch('os.mkdir') as mock_mkdir, \
         patch('os.path.exists') as mock_exists, \
         patch('shutil.rmtree') as mock_rmtree:
        yield {
            'open': mock_open,
            'remove': mock_remove, 
            'mkdir': mock_mkdir,
            'exists': mock_exists,
            'rmtree': mock_rmtree
        }


@pytest.fixture
def sample_comic_data():
    """
    Sample comic data for testing Comic class
    """
    return {
        'code': 0,
        'data': {
            'title': 'Test Comic',
            'author_name': ['Test Author'],
            'styles': ['Action', 'Adventure'],
            'evaluate': 'A test comic for unit testing',
            'total': 10,
            'ep_list': [
                {
                    'id': 1,
                    'is_locked': False,
                    'ord': 1,
                    'short_title': 'Episode 1'
                },
                {
                    'id': 2,
                    'is_locked': True,
                    'ord': 2,
                    'short_title': 'Episode 2'
                }
            ]
        }
    }


@pytest.fixture
def sample_episode_data():
    """
    Sample episode data for testing Episode class
    """
    return {
        'id': 1,
        'is_locked': False,
        'ord': 1,
        'short_title': 'Test Episode'
    }


@pytest.fixture
def sample_image_response():
    """
    Sample image response data for testing image downloads
    """
    return {
        'data': {
            'images': [
                {'path': '/test/image1.jpg'},
                {'path': '/test/image2.jpg'}
            ]
        }
    }


@pytest.fixture
def sample_token_response():
    """
    Sample token response for image downloads
    """
    return {
        'data': [
            {'token': 'test_token_1', 'url': 'https://example.com/image1.jpg'},
            {'token': 'test_token_2', 'url': 'https://example.com/image2.jpg'}
        ]
    }


@pytest.fixture
def mock_console():
    """
    Mock rich console for testing console output
    """
    with patch('main.console') as mock_console:
        yield mock_console


@pytest.fixture  
def mock_input():
    """
    Mock input function for testing user input
    """
    with patch('builtins.input') as mock_input:
        yield mock_input


@pytest.fixture
def mock_retry():
    """
    Mock retry decorator to avoid actual retries in tests
    """
    def mock_retry_decorator(*args, **kwargs):
        def decorator(func):
            return func
        return decorator
    
    with patch('main.retry', side_effect=mock_retry_decorator):
        yield


@pytest.fixture
def mock_threading():
    """
    Mock threading to avoid actual threading in tests
    """
    with patch('main.threading.Thread') as mock_thread:
        mock_thread.return_value.start = Mock()
        mock_thread.return_value.join = Mock()
        yield mock_thread