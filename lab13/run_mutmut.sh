#!/usr/bin/env bash
# Нэг тестийн багцад mutmut ажиллуулна: ./run_mutmut.sh tests_ai1
set -e
suite="$1"
rm -rf mutants setup.cfg
cat > setup.cfg <<CFG
[mutmut]
source_paths = calc.py
also_copy =
    $suite
    pytest.ini
pytest_add_cli_args_test_selection = $suite
CFG
mutmut run 2>&1 | tail -3
echo "--- survived ---"
mutmut results 2>&1 | grep -v ": killed" || true
if [ -n "$SHOW" ]; then
  for m in $(mutmut results 2>&1 | grep survived | awk -F: '{print $1}'); do mutmut show "$m" 2>&1 | grep -E "^[-+] " ; echo "  ($m)"; done
fi
rm -rf mutants setup.cfg
