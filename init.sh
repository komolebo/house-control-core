#!/bin/sh

# Check for COMSPEC environment variable (works for typical Windows and Cygwin/MSYS)
if [ -n "$COMSPEC" ]; then
  isWindows=true
else
  isWindows=false
fi

# Define function1 (replace with your actual function)
function initOnLinux() {
  sudo apt install virtualenv
  pip install --upgrade virtualenv

  rm -rf venv
  virtualenv -p python3 venv

  . venv/bin/activate
}

# Define function2 (replace with your actual function)
function initOnWindows() {
  pip install --upgrade virtualenv

  rm -rf venv
  python -m venv venv
  source venv/Scripts/Activate
}

# Call the appropriate function based on OS
if $isWindows; then
  initOnWindows
else
  initOnLinux
fi

pip install -r requirements.txt