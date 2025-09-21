#!/usr/bin/env python3
"""
Simplified Python script for numpy and pandas data processing operations.
This script will be called from C++ via pybind11.
"""

import numpy as np
import pandas as pd
import json
import time
from typing import Dict, Any, List


def create_sample_dataframe() -> pd.DataFrame:
    """Create a sample DataFrame for demonstration purposes."""
    np.random.seed(42)
    n_rows = 1000  # Increased size for more processing time
    
    data = {
        'id': range(1, n_rows + 1),
        'age': np.random.randint(18, 80, n_rows),
        'salary': np.random.normal(50000, 15000, n_rows),
        'score': np.random.uniform(0, 100, n_rows)
    }
    
    return pd.DataFrame(data)


def process_numpy_array(data: List[float]) -> Dict[str, Any]:
    """Process a list of numbers using numpy operations with some computational overhead."""
    try:
        arr = np.array(data, dtype=np.float64)
        
        if arr.size == 0:
            return {"error": "Empty array provided"}
        
        # Add some computational overhead by creating a large matrix and doing operations
        start_time = time.time()
        
        # Create a larger matrix for processing
        matrix_size = min(1000, len(arr) * 10)
        large_matrix = np.random.rand(matrix_size, matrix_size)
        
        # Perform some matrix operations that take time
        result_matrix = np.dot(large_matrix, large_matrix.T)
        eigenvals = np.linalg.eigvals(result_matrix[:100, :100])  # Smaller subset for stability
        
        # Calculate basic statistics on the original array
        stats = {
            "array_shape": arr.shape,
            "array_size": arr.size,
            "mean": float(np.mean(arr)),
            "std": float(np.std(arr)),
            "min": float(np.min(arr)),
            "max": float(np.max(arr)),
            "sum": float(np.sum(arr))
        }
        
        # Add matrix processing results
        stats.update({
            "matrix_operations_completed": True,
            "matrix_size": matrix_size,
            "largest_eigenvalue": float(np.max(eigenvals.real)),
            "processing_time_seconds": time.time() - start_time
        })
        
        return stats
        
    except Exception as e:
        return {"error": str(e)}


def analyze_dataframe_stats(df: pd.DataFrame) -> Dict[str, Any]:
    """Analyze DataFrame statistics with some computational overhead."""
    try:
        if df.empty:
            return {"error": "Empty DataFrame provided"}
        
        start_time = time.time()
        
        # Basic info
        info = {
            "shape": df.shape,
            "columns": list(df.columns),
            "memory_usage": int(df.memory_usage(deep=True).sum())
        }
        
        # Calculate statistics for numeric columns
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        numeric_stats = {}
        
        for col in numeric_cols:
            # Add some computational overhead with rolling calculations
            rolling_mean = df[col].rolling(window=50, min_periods=1).mean()
            rolling_std = df[col].rolling(window=50, min_periods=1).std()
            
            numeric_stats[col] = {
                "count": int(df[col].count()),
                "mean": float(df[col].mean()),
                "std": float(df[col].std()),
                "min": float(df[col].min()),
                "max": float(df[col].max()),
                "rolling_mean_avg": float(rolling_mean.mean()),
                "rolling_std_avg": float(rolling_std.mean())
            }
        
        # Add correlation calculation for extra processing time
        if len(numeric_cols) >= 2:
            corr_matrix = df[numeric_cols].corr()
            # Find the strongest correlation
            max_corr = 0
            for i in range(len(corr_matrix.columns)):
                for j in range(i+1, len(corr_matrix.columns)):
                    corr_val = abs(corr_matrix.iloc[i, j])
                    if corr_val > max_corr:
                        max_corr = corr_val
            
            info["max_correlation"] = float(max_corr)
        
        result = {
            "basic_info": info,
            "numeric_statistics": numeric_stats,
            "processing_time_seconds": time.time() - start_time
        }
        
        return result
        
    except Exception as e:
        return {"error": str(e)}


def main():
    """Main function for testing the script directly."""
    print("Testing simplified data_processor.py")
    
    # Test numpy array processing
    test_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 2, 3, 4, 5]
    print("Processing numpy array...")
    numpy_result = process_numpy_array(test_array)
    print(f"Numpy processing result: {json.dumps(numpy_result, indent=2)}")
    
    # Test DataFrame operations
    print("Creating sample DataFrame...")
    df = create_sample_dataframe()
    print(f"Created sample DataFrame with shape: {df.shape}")
    
    # Test DataFrame statistics
    print("Analyzing DataFrame statistics...")
    df_stats = analyze_dataframe_stats(df)
    print(f"DataFrame statistics: {json.dumps(df_stats, indent=2)}")


if __name__ == "__main__":
    main()
