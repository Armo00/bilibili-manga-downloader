"""
Validation tests to verify the testing infrastructure works correctly
"""
import pytest
import sys
import os

# Add project root to Python path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main


class TestValidation:
    """Test suite to validate testing infrastructure setup"""
    
    def test_pytest_working(self):
        """Basic test to verify pytest is working"""
        assert True
    
    def test_imports_work(self):
        """Test that we can import the main module"""
        assert hasattr(main, 'Comic')
        assert hasattr(main, 'Episode')
        assert hasattr(main, '_time')
        assert hasattr(main, 'info')
        assert hasattr(main, 'error')
    
    def test_fixtures_available(self, temp_dir, mock_requests):
        """Test that fixtures from conftest.py are available"""
        assert temp_dir is not None
        assert os.path.exists(temp_dir)
        assert 'get' in mock_requests
        assert 'post' in mock_requests
    
    def test_sample_data_fixtures(self, sample_comic_data, sample_episode_data):
        """Test sample data fixtures"""
        assert sample_comic_data['code'] == 0
        assert sample_comic_data['data']['title'] == 'Test Comic'
        assert sample_episode_data['id'] == 1
        assert sample_episode_data['short_title'] == 'Test Episode'
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker works"""
        assert True
    
    @pytest.mark.integration 
    def test_integration_marker(self):
        """Test that integration marker works"""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker works"""
        assert True
    
    def test_utility_functions(self):
        """Test utility functions from main module"""
        # Test isInt function
        assert main.isInt("123") == True
        assert main.isInt("abc") == False
        assert main.isInt("12.34") == False
        
        # Test ceil function  
        assert main.ceil(5) == 5
        assert main.ceil(5.2) == 6
        assert main.ceil(5.0) == 6
    
    def test_splitThreads_function(self):
        """Test splitThreads utility function"""
        data = list(range(10))  # [0,1,2,3,4,5,6,7,8,9]
        chunks = list(main.splitThreads(data, 3))
        
        assert len(chunks) == 4  # ceil(10/3) = 4
        assert chunks[0] == [0, 1, 2]
        assert chunks[1] == [3, 4, 5]
        assert chunks[2] == [6, 7, 8]
        assert chunks[3] == [9]
    
    def test_environment_setup(self):
        """Test that test environment is properly configured"""
        # Verify we're running in test mode
        assert 'pytest' in sys.modules
        
        # Verify coverage is available if configured
        try:
            import coverage
            assert coverage is not None
        except ImportError:
            # Coverage might not be installed yet, that's ok for validation
            pass