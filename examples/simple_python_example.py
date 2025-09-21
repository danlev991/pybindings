#!/usr/bin/env python3
"""
Simple Python example demonstrating the header-only pybind11 wrapper.
"""

import sys
import os
import json

# Add the simple Python module to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python_simple'))

try:
    import simple_pybindings
    print("✓ Simple pybindings module imported successfully!")
except ImportError as e:
    print(f"✗ Failed to import simple_pybindings: {e}")
    sys.exit(1)

def test_direct_functions():
    """Test the convenience functions for direct Python function calls."""
    print("\n=== Testing Direct Functions ===")
    
    # Initialize Python (if not already done)
    if not simple_pybindings.is_python_initialized():
        print("Initializing Python...")
        if not simple_pybindings.initialize_python():
            print("✗ Failed to initialize Python")
            return
        print("✓ Python initialized successfully")
    
    # Test numpy array processing
    print("\n--- Testing numpy array processing ---")
    result = simple_pybindings.execute_python_function(
        "data_processor", 
        "process_numpy_array",
        ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    )
    print(f"Result: {result}")
    
    # Test with JSON arguments
    print("\n--- Testing JSON function calls ---")
    json_data = json.dumps([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])
    result = simple_pybindings.execute_python_function_with_json(
        "data_processor",
        "process_numpy_array",
        json_data
    )
    print(f"JSON Result: {result}")

def test_wrapper_class():
    """Test the SimplePythonWrapper class."""
    print("\n=== Testing SimplePythonWrapper Class ===")
    
    # Create wrapper instance
    wrapper = simple_pybindings.SimplePythonWrapper()
    
    # Test DataFrame analysis
    print("\n--- Testing DataFrame analysis ---")
    
    # First create a sample DataFrame
    create_result = wrapper.execute_function_with_json(
        "data_processor",
        "create_sample_dataframe",
        "{}"
    )
    print(f"DataFrame creation result: {create_result}")
    
    # Test batch processing
    print("\n--- Testing batch processing ---")
    batch_data = json.dumps([
        [1, 2, 3, 4, 5],
        {"x": [1, 2, 3], "y": [4, 5, 6]},
        [10, 20, 30, 40, 50]
    ])
    
    batch_result = wrapper.execute_function_with_json(
        "data_processor",
        "process_data_batch",
        batch_data
    )
    print(f"Batch processing result: {batch_result}")
    
    # Test error handling
    print("\n--- Testing error handling ---")
    error_result = wrapper.execute_function(
        "data_processor",
        "non_existent_function",
        []
    )
    print(f"Error result: {error_result}")
    print(f"Last error: {wrapper.get_last_error()}")
    
    # Clear error
    wrapper.clear_error()
    print("Error cleared")

def test_data_processor_functions():
    """Test various data processor functions."""
    print("\n=== Testing Data Processor Functions ===")
    
    wrapper = simple_pybindings.SimplePythonWrapper()
    
    # Test correlation matrix calculation
    print("\n--- Testing correlation analysis ---")
    corr_result = wrapper.execute_function_with_json(
        "data_processor",
        "calculate_correlation_matrix",
        "{}"  # Will use the sample DataFrame
    )
    print(f"Correlation result: {corr_result}")
    
    # Test advanced operations
    print("\n--- Testing advanced operations ---")
    advanced_result = wrapper.execute_function_with_json(
        "data_processor",
        "perform_advanced_operations",
        "{}"  # Will use the sample DataFrame
    )
    print(f"Advanced operations result: {advanced_result}")

def main():
    """Main function to run all tests."""
    print("Simple Header-Only Python Wrapper Example")
    print("=" * 50)
    
    try:
        # Test direct functions
        test_direct_functions()
        
        # Test wrapper class
        test_wrapper_class()
        
        # Test data processor functions
        test_data_processor_functions()
        
        print("\n✓ All tests completed successfully!")
        
    except Exception as e:
        print(f"✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Finalize Python
        if simple_pybindings.is_python_initialized():
            simple_pybindings.finalize_python()
            print("Python finalized")

if __name__ == "__main__":
    main()
