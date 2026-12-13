#!/usr/bin/env bash
py main.py -i data/products.json -o data/output.json --category book --discount 10
py main.py -i data/products.json --discount 15 --tax 0.2 --mode process -v
py main.py -i data/products.json --category book --mode analyze
py main.py -i data/products.json --mode stats
