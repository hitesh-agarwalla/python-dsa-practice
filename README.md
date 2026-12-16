# Python DSA Practice

A collection of data-structure and algorithm solutions written in Python.

## Problem: Longest Valid Parentheses

**File:** `stack/longest_valid_parentheses.py`

Given a string containing only `(` and `)`, return the length of the longest contiguous substring that is well-formed.

### Approach: Stack of indices

- Start with `-1` in the stack. It acts as the boundary before the current valid substring.
- When the character is `(`, push its index.
- When the character is `)`, pop the previous index.
- If the stack becomes empty, the current `)` is unmatched, so push its index as the new boundary.
- Otherwise, calculate the current valid length as `current_index - stack[-1]` and update the maximum.

### Complexity

- **Time:** `O(n)` — each character is processed once.
- **Space:** `O(n)` — in the worst case, the stack can store all opening-parenthesis indices.

### Sample cases

| Input | Output |
|---|---:|
| `(()` | `2` |
| `)()())` | `4` |
| empty string | `0` |
| `()(())` | `6` |

### Run locally

```bash
python stack/longest_valid_parentheses.py
```

Enter a parentheses string and press Enter. For an empty string, press Enter without typing anything.
