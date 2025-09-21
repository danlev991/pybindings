# Simple header-only pybind11 build configuration
CXX = g++
CXXFLAGS = -std=c++17 -fPIC -O2 -Wall -Wextra
INCLUDES = -I/usr/include/python3.10 -I/home/vscode/.local/lib/python3.10/site-packages/pybind11/include -Isrc
LDFLAGS = -shared -fPIC
LIBS = -lpython3.10 -lpthread

# Directories
SRC_DIR = src
BUILD_DIR = build_simple
PYTHON_DIR = python_simple
EXAMPLES_DIR = examples
SCRIPTS_DIR = python_scripts

# Source files (only the simple bindings)
SIMPLE_MODULE_SOURCE = $(SRC_DIR)/simple_bindings.cpp
SIMPLE_EXAMPLE_SOURCE = $(EXAMPLES_DIR)/simple_cpp_example.cpp

# Object files
SIMPLE_MODULE_OBJECT = $(BUILD_DIR)/simple_bindings.o
SIMPLE_EXAMPLE_OBJECT = $(BUILD_DIR)/simple_cpp_example.o

# Targets
SIMPLE_PYTHON_MODULE = $(PYTHON_DIR)/simple_pybindings.so
SIMPLE_CPP_EXAMPLE = $(BUILD_DIR)/simple_cpp_example

# Default target
all: $(SIMPLE_PYTHON_MODULE) $(SIMPLE_CPP_EXAMPLE)

# Create directories
$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

$(PYTHON_DIR):
	mkdir -p $(PYTHON_DIR)

# Simple Python module (header-only)
$(SIMPLE_PYTHON_MODULE): $(SIMPLE_MODULE_OBJECT) | $(PYTHON_DIR)
	$(CXX) $(LDFLAGS) -o $@ $< $(LIBS)

# Simple C++ example
$(SIMPLE_CPP_EXAMPLE): $(SIMPLE_EXAMPLE_OBJECT) | $(BUILD_DIR)
	$(CXX) -o $@ $< $(LIBS)

# Object file rules
$(BUILD_DIR)/%.o: $(SRC_DIR)/%.cpp | $(BUILD_DIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

$(BUILD_DIR)/%.o: $(EXAMPLES_DIR)/%.cpp | $(BUILD_DIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

# Copy Python scripts to build directory
copy-scripts: $(BUILD_DIR)
	cp -r $(SCRIPTS_DIR) $(BUILD_DIR)/

# Clean build files
clean:
	rm -rf $(BUILD_DIR)
	rm -rf $(PYTHON_DIR)

# Install (copy module to Python path)
install: $(SIMPLE_PYTHON_MODULE)
	@echo "Simple Python module built at: $(SIMPLE_PYTHON_MODULE)"
	@echo "Add $(PWD)/$(PYTHON_DIR) to PYTHONPATH to use the module"

# Test the build
test: $(SIMPLE_PYTHON_MODULE) copy-scripts
	@echo "Testing simple Python module import..."
	python3 -c "import sys; sys.path.insert(0, '$(PYTHON_DIR)'); import simple_pybindings; print('Simple module imported successfully!')"

# Run C++ example
run-cpp-example: $(SIMPLE_CPP_EXAMPLE) copy-scripts
	cd $(BUILD_DIR) && ./simple_cpp_example

# Run Python example
run-python-example: $(SIMPLE_PYTHON_MODULE) copy-scripts
	python3 $(EXAMPLES_DIR)/simple_python_example.py

# Help
help:
	@echo "Simple header-only pybind11 build targets:"
	@echo "  all              - Build everything (default)"
	@echo "  $(SIMPLE_PYTHON_MODULE)  - Build simple Python module"
	@echo "  $(SIMPLE_CPP_EXAMPLE)    - Build simple C++ example"
	@echo "  copy-scripts      - Copy Python scripts to build directory"
	@echo "  clean            - Remove all build files"
	@echo "  install          - Show installation instructions"
	@echo "  test             - Test simple Python module import"
	@echo "  run-cpp-example  - Run simple C++ example"
	@echo "  run-python-example - Run simple Python example"
	@echo "  help             - Show this help"

.PHONY: all clean install test run-cpp-example run-python-example copy-scripts help
