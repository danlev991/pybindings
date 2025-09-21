#include "simple_python_wrapper.h"

PYBIND11_MODULE(simple_pybindings, m) {
    m.doc() = "Simple header-only Python wrapper using pybind11";
    
    // SimplePythonWrapper class
    py::class_<pybindings::SimplePythonWrapper>(m, "SimplePythonWrapper")
        .def(py::init<>())
        .def("execute_function_with_json", &pybindings::SimplePythonWrapper::execute_function_with_json,
             "Execute a Python function with JSON argument (thread-safe)",
             py::arg("module_name"), py::arg("function_name"), py::arg("json_arg") = "{}")
        .def("get_last_error", &pybindings::SimplePythonWrapper::get_last_error,
             "Get the last error message")
        .def("clear_error", &pybindings::SimplePythonWrapper::clear_error,
             "Clear error message")
        .def_static("initialize", &pybindings::SimplePythonWrapper::initialize,
                    "Initialize Python interpreter (call once per process)")
        .def_static("finalize", &pybindings::SimplePythonWrapper::finalize,
                    "Finalize Python interpreter (call once per process)")
        .def_static("is_initialized", &pybindings::SimplePythonWrapper::is_initialized,
                    "Check if Python interpreter is initialized")
        .def_static("enable_external_threading", &pybindings::SimplePythonWrapper::enable_external_threading,
                    "Enable external threading by releasing GIL for external threads");
    
}
