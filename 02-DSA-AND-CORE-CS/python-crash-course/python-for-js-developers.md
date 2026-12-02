# 🐍 Python Crash Course for JavaScript / TypeScript Developers

As a JavaScript/TypeScript developer, Python syntax for DSA and AI will feel very natural once you map the mental models:

---

## ⚡ Quick Syntax Translation Table

| Concept | JavaScript / TypeScript | Python 3 |
|---|---|---|
| **Array / List** | `let arr = [1, 2, 3]; arr.push(4); arr.pop();` | `arr = [1, 2, 3]; arr.append(4); arr.pop()` |
| **Object / Dict** | `const map = { a: 1 }; map['b'] = 2;` | `d = {'a': 1}; d['b'] = 2` |
| **Set** | `const s = new Set([1, 2]); s.add(3); s.has(2);` | `s = {1, 2}; s.add(3); 2 in s` |
| **Default Dict** | `map[k] = (map[k] || 0) + 1;` | `from collections import defaultdict; count = defaultdict(int); count[k] += 1` |
| **Frequency Counter**| Custom loop or reduce | `from collections import Counter; count = Counter(nums)` |
| **Sorting** | `arr.sort((a, b) => a - b);` | `arr.sort()` or `sorted(arr, key=lambda x: x[0])` |
| **Min Heap** | Custom Heap class or priority queue library | `import heapq; h = []; heapq.heappush(h, val); min_val = heapq.heappop(h)` |
| **Max Heap** | Custom Heap class | Store inverted values: `heapq.heappush(h, -val); max_val = -heapq.heappop(h)` |
| **Queue (FIFO)** | `arr.shift()` (slow O(n)) | `from collections import deque; q = deque(); q.append(1); q.popleft()` |
| **String Join** | `arr.join('')` | `''.join(arr)` |
| **Slicing (Subarray)** | `arr.slice(start, end)` | `arr[start:end]` (and reverse: `arr[::-1]`) |

---

## 🎯 Pythonic Idioms for LeetCode

### 1. List Comprehension
```python
# Instead of:
squares = []
for x in range(10):
    if x % 2 == 0:
        squares.append(x**2)

# Use:
squares = [x**2 for x in range(10) if x % 2 == 0]
```

### 2. Enumerate & Zip
```python
# Iterating with index
for idx, val in enumerate(nums):
    print(idx, val)

# Iterating two lists in parallel
for a, b in zip(list1, list2):
    print(a, b)
```

### 3. Hash Map Lookup with `.get()`
```python
# Avoid KeyError
count = d.get(key, 0)
```

