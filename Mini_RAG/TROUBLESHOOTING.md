# Troubleshooting Guide

## Common Installation Issues

### 1. Visual C++ Build Tools Error (for PyTorch)

**Error**: `Microsoft Visual C++ 14.0 or greater is required`

**Solution**:
- Download and install [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
- Or install Visual Studio with C++ development tools
- Restart your terminal and try again

### 2. Network/Download Errors

**Error**: Connection timeout, SSL errors, or download failures

**Solutions**:
```bash
# Use a different index URL (faster mirrors)
pip install -r requirements.txt -i https://pypi.org/simple

# Increase timeout
pip install -r requirements.txt --default-timeout=100

# Use pip with retries
pip install -r requirements.txt --retries 5
```

### 3. Permission Errors

**Error**: `Permission denied` or `access denied`

**Solutions**:
```bash
# Install for current user only (recommended)
pip install -r requirements.txt --user

# Or use virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
```

### 4. Out of Memory During Installation

**Error**: Memory errors when installing torch

**Solutions**:
- Install packages one by one:
```bash
pip install numpy
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install sentence-transformers
pip install scikit-learn
pip install transformers
pip install pandas
```

### 5. Python Version Compatibility

**Error**: Package requires different Python version

**Solution**:
- Ensure you're using Python 3.8 or higher
- Check version: `python --version`
- Consider using Python 3.9 or 3.10 for best compatibility

### 6. Alternative: Install CPU-only PyTorch (Smaller Download)

If torch installation is failing due to size, use CPU-only version:

```bash
# First install CPU-only torch (much smaller)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Then install other packages
pip install sentence-transformers scikit-learn transformers pandas
```

### 7. Step-by-Step Installation

If all else fails, install packages individually:

```bash
pip install numpy
pip install scikit-learn
pip install pandas
pip install transformers
pip install sentence-transformers
```

### 8. Using Conda (Alternative)

If pip continues to fail, try conda:

```bash
conda create -n hiver_rag python=3.10
conda activate hiver_rag
conda install pytorch cpuonly -c pytorch
pip install sentence-transformers scikit-learn transformers pandas
```

## Verification

After installation, verify everything works:

```bash
python -c "import sentence_transformers; print('OK')"
python -c "import sklearn; print('OK')"
python -c "import torch; print('OK')"
```

## Getting Help

If you continue to experience issues:

1. Share the **complete error message** from your terminal
2. Share your Python version: `python --version`
3. Share your operating system details
4. Try installing in a fresh virtual environment

