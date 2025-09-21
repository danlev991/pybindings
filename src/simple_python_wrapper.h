#pragma once

#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/embed.h>
#include <string>
#include <vector>
#include <memory>
#include <mutex>
#include <atomic>
#include <thread>

namespace py = pybind11;

namespace pybindings {

/**
 * Simple header-only Python wrapper using pybind11.
 * Provides thread-safe execution of Python functions with minimal overhead.
 */
class SimplePythonWrapper {
public:
    SimplePythonWrapper() = default;
    ~SimplePythonWrapper() = default;

    // Disable copy constructor and assignment operator
    SimplePythonWrapper(const SimplePythonWrapper&) = delete;
    SimplePythonWrapper& operator=(const SimplePythonWrapper&) = delete;

    /**
     * Initialize Python interpreter (call once per process)
     */
    static bool initialize() {
        std::lock_guard<std::mutex> lock(init_mutex_);
        
        if (!initialized_) {
            try {
                // Configure Python for multi-threading
                py::initialize_interpreter();
                
                // Add current directory and python_scripts to Python path
                py::exec(R"(
                    import sys
                    sys.path.append('.')
                    sys.path.append('./python_scripts')
                    sys.path.append('/workspaces/pybindings/python_scripts')

                    # Configure threading
                    import threading
                    import _thread
                    )");
                
                initialized_ = true;
                return true;
            } catch (const std::exception& e) {
                static_last_error_ = std::string("Failed to initialize Python: ") + e.what();
                return false;
            }
        }
        return true;
    }

    /**
     * Finalize Python interpreter (call once per process)
     */
    static void finalize() {
        std::lock_guard<std::mutex> lock(init_mutex_);
        
        if (initialized_) {
            try {
                py::finalize_interpreter();
                initialized_ = false;
            } catch (const std::exception& e) {
                static_last_error_ = std::string("Failed to finalize Python: ") + e.what();
            }
        }
    }

    /**
     * Check if Python is initialized
     */
    static bool is_initialized() {
        return initialized_;
    }


    /**
     * Ensure GIL is released for external threading scenarios.
     * Call this once after Python initialization to allow external threads
     * to call the library methods concurrently.
     */
    static void enable_external_threading() {
        static py::gil_scoped_release* global_release = nullptr;
        if (global_release == nullptr) {
            global_release = new py::gil_scoped_release();
        }
    }


    /**
     * Execute a Python function with JSON argument.
     * This method is thread-safe and can be called from multiple external threads.
     * It handles GIL management automatically for concurrent execution.
     */
    std::string execute_function_with_json(const std::string& module_name,
                                          const std::string& function_name,
                                          const std::string& json_arg = "{}") {
        // Acquire GIL for this thread - this will block until GIL is available
        py::gil_scoped_acquire acquire;
        
        try {
            if (!is_initialized()) {
                return R"({"error": "Python not initialized. Call initialize() first."})";
            }

            // Import the module
            py::module_ module = py::module_::import(module_name.c_str());
            
            // Get the function
            py::object func = module.attr(function_name.c_str());
            
            // Parse JSON argument
            py::object json_module = py::module_::import("json");
            py::object json_data = json_module.attr("loads")(json_arg);
            
            // Call the function
            py::object result = func(json_data);
            
            // Convert result to JSON string
            return py::str(result).cast<std::string>();
            
        } catch (const std::exception& e) {
            last_error_ = std::string("Execution error: ") + e.what();
            return R"({"error": ")" + last_error_ + R"("})";
        }
    }




    /**
     * Get the last error message
     */
    std::string get_last_error() const {
        return last_error_;
    }

    /**
     * Clear error message
     */
    void clear_error() {
        last_error_.clear();
    }

private:
    std::string last_error_;
    
    // Static members for Python initialization
    static std::atomic<bool> initialized_;
    static std::mutex init_mutex_;
    static std::string static_last_error_;
};

// Static member definitions
std::atomic<bool> SimplePythonWrapper::initialized_{false};
std::mutex SimplePythonWrapper::init_mutex_;
std::string SimplePythonWrapper::static_last_error_;

} // namespace pybindings

