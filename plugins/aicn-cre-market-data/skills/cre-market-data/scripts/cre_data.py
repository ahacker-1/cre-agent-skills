#!/usr/bin/env python3
"""Entry point for the CRE public-data pack. Standard library only (Python 3.8+).

Usage:  python3 cre_data.py snapshot --address "600 Biscayne Blvd, Miami, FL 33132"
Run:    python3 cre_data.py --help
"""
import os
import sys

sys.dont_write_bytecode = True  # the tool writes nothing to disk, not even bytecode caches

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "cre_data_lib"))

import cd_cli  # noqa: E402

if __name__ == "__main__":
    sys.exit(cd_cli.main())
