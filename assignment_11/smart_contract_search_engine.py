"""
Assignment 11: Smart Contract Search Engine (Basic)
----------------------------------------------------
This script scans Solidity files and supports keyword search.

Features:
- Build in-memory index of .sol files
- Search by keywords (case-insensitive)
- Show matching lines
"""

import os


def collect_solidity_files(root_folder):
    sol_files = []
    for root, _, files in os.walk(root_folder):
        for file in files:
            if file.endswith(".sol"):
                sol_files.append(os.path.join(root, file))
    return sol_files


def build_index(sol_files):
    index = {}
    for path in sol_files:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        index[path] = lines
    return index


def search_index(index, keyword):
    keyword = keyword.lower()
    results = []

    for file_path, lines in index.items():
        for line_no, line in enumerate(lines, start=1):
            if keyword in line.lower():
                results.append((file_path, line_no, line.strip()))

    return results


if __name__ == "__main__":
    target_folder = "."  # current assignment folder or project root
    files = collect_solidity_files(target_folder)

    if not files:
        print("No Solidity files found.")
        raise SystemExit(0)

    index = build_index(files)

    print("Indexed Solidity files:")
    for f in files:
        print("-", f)

    keyword = input("\nEnter keyword to search (example: transfer, require, mapping): ").strip()
    matches = search_index(index, keyword)

    print(f"\nFound {len(matches)} matches for '{keyword}':")
    for file_path, line_no, content in matches:
        print(f"{file_path}:{line_no} -> {content}")
