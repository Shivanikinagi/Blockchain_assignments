# Assignment 11: Smart Contract Search Engine

## 1. Objective
Build a small search engine that indexes Solidity files and finds keyword matches.

## 2. Theory
A search engine has basic stages:
1. Document collection
2. Index building
3. Query processing
4. Result retrieval

In this assignment:
- Documents = `.sol` files
- Index = in-memory dictionary `{file_path: lines}`
- Retrieval = line-level keyword matching

## 3. Practical File
- `smart_contract_search_engine.py`

Functions:
- `collect_solidity_files()`
- `build_index()`
- `search_index()`

## 4. Why This Is Useful
Useful for smart contract auditing and learning:
- quickly find `transfer`, `require`, `owner`, `mapping`, etc.
- inspect contract patterns across files

## 5. Expected Output
Run from folder containing Solidity files:
```bash
python smart_contract_search_engine.py
```
Then enter keyword.
Output shows:
- matched file path
- line number
- line content

## 6. Theoretical Extension
You can improve this search engine with:
- inverted index: `term -> list of locations`
- ranking using TF-IDF
- regex search for audit patterns
