#include <iostream>
#include <thread>
#include <vector>
#include <chrono>
#include <iomanip>
#include "simple_python_wrapper.h"
#include <pybind11/pybind11.h>

using namespace pybindings;


void webserver_worker_thread(int thread_id, int num_requests) {
    SimplePythonWrapper wrapper;
    
    std::cout << "Web server thread " << thread_id << " processing " << num_requests << " requests" << std::endl;
    
    for (int i = 0; i < num_requests; ++i) {
        // Create a test request
        std::string json_data = "[";
        for (int j = 0; j < 10; ++j) {
            if (j > 0) json_data += ", ";
            json_data += std::to_string((thread_id + 1) * 100 + j + i);
        }
        json_data += "]";
        
        auto start_time = std::chrono::high_resolution_clock::now();
        
        // Call the library method - this should be thread-safe
        std::string result = wrapper.execute_function_with_json("data_processor", "process_numpy_array", json_data);
        
        auto end_time = std::chrono::high_resolution_clock::now();
        auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(end_time - start_time);
        
        std::cout << "Thread " << thread_id << " request " << i << " completed in " 
                  << duration.count() << " ms" << std::endl;
    }
    
    std::cout << "Web server thread " << thread_id << " completed successfully" << std::endl;
}

void test_webserver_scenario() {
    std::cout << "\n=== Web Server Scenario Test ===" << std::endl;
    std::cout << "Simulating a web server with its own threads calling the library" << std::endl;
    
    // Simulate a web server with multiple threads calling the library
    const int num_webserver_threads = 64;
    const int requests_per_thread = 64;
    
    std::vector<std::thread> webserver_threads;
    
    auto start_time = std::chrono::high_resolution_clock::now();
    
    // Start web server threads (simulating external threading)
    for (int i = 0; i < num_webserver_threads; ++i) {
        webserver_threads.emplace_back(webserver_worker_thread, i, requests_per_thread);
    }
    
    // Wait for all web server threads to complete
    for (auto& thread : webserver_threads) {
        thread.join();
    }
    
    auto end_time = std::chrono::high_resolution_clock::now();
    auto total_duration = std::chrono::duration_cast<std::chrono::milliseconds>(end_time - start_time);
    
    std::cout << "\nAll web server threads completed successfully!" << std::endl;
    std::cout << "Total processing time: " << total_duration.count() << " ms" << std::endl;
    std::cout << "Total requests: " << (num_webserver_threads * requests_per_thread) << std::endl;
    std::cout << "Average time per request: " << (total_duration.count() / (num_webserver_threads * requests_per_thread)) << " ms" << std::endl;
}


int main() {
    std::cout << "=== Simplified Data Processor Test ===" << std::endl;
    
    // Initialize Python
    if (!SimplePythonWrapper::initialize()) {
        std::cerr << "Failed to initialize Python interpreter" << std::endl;
        return 1;
    }
    
    std::cout << "Python interpreter initialized successfully" << std::endl;
    
    // Enable external threading - this releases the GIL so external threads can call the library
    SimplePythonWrapper::enable_external_threading();
    std::cout << "External threading enabled - GIL released for external threads" << std::endl;
    
    try {
        // Test webserver scenario - library handles all threading and GIL management
        test_webserver_scenario();
        
    } catch (const std::exception& e) {
        std::cerr << "Error during testing: " << e.what() << std::endl;
        return 1;
    }
    
    std::cout << "\n=== All Tests Completed Successfully ===" << std::endl;
    
    return 0;
}
