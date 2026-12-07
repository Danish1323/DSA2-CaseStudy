# Guide 05: Stacks, Queues, Circular Queues, Deques & Expression Evaluation
**Covers: DSA-1 Modules 3 (Stacks) & 4 (Queues) + Direct Link to Case Study No. 124**

---

## Part 1: Stack — LIFO (Last-In, First-Out)

### 1. What Is a Stack? (Real-World Intuition)
Imagine a stack of cafeteria trays (or a narrow Pringles can):
- You can only place a new tray **on top** (`push`).
- You can only pick up the **top** tray (`pop`).
- The **last** item you put in is always the **first** item to come out (**LIFO**).

### Operations & Complexities (All **`O(1)`**!)
| Operation | Meaning | Python `list` |
|---|---|---|
| `push(x)` | Put `x` on top | `stack.append(x)` |
| `pop()` | Remove & return top item | `stack.pop()` |
| `peek() / top()` | Look at top item without removing | `stack[-1]` |
| `is_empty()` | Check if empty | `len(stack) == 0` |
| `size()` | Count items | `len(stack)` |

### Why Stacks Are Everywhere in Computer Science
1. **The Function Call Stack:** Every time function A calls function B, B's local variables sit on top of A. When B finishes (`return`), B pops off and A resumes! *(When recursion goes > 1,000 levels deep in Python, this stack overflows -> `RecursionError`!)*
2. **Undo / Redo & Browser Back Button:** Every page visited pushes onto the history stack; pressing Back pops the last page.
3. **Iterative DFS & Scanline Flood Fill:** Replaces the call stack with an explicit Python `list` on the heap!

---

### Application 1: Balanced Parentheses (`(`, `[`, `{`)
**Why naive counting fails:** `"([)]"` has 1 `(`, 1 `)`, 1 `[`, 1 `]`—equal counts, yet INVALID because `[` opened *most recently* so `]` must close *before* `)`! That **"most recent must close first"** rule screams **Stack**!

**Dry Run on `"{[()]}"`:**
- `'{'` -> push `'{'`. Stack: `['{']`
- `'['` -> push `'['`. Stack: `['{', '[']`
- `'('` -> push `'('`. Stack: `['{', '[', '(']`
- `')'` -> pop `'('`. Matches `')'`? Yes! Stack: `['{', '[']`
- `']'` -> pop `'['`. Matches `']'`? Yes! Stack: `['{']`
- `'}'` -> pop `'{'`. Matches `'}'`? Yes! Stack: `[]` -> **Empty -> `True`!**

```python
def is_valid_parentheses(s):
    matching_open = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in matching_open:
            if not stack or stack.pop() != matching_open[ch]:
                return False
    return len(stack) == 0    # Must be empty at the end (catches unclosed "(("!)
```
- **Time:** `O(n)` | **Space:** `O(n)`.

---

### Application 2: Infix, Postfix & Prefix Expressions (Classic DSA-1 Exam Topic!)

Humans write **Infix** (`(3 + 4) * 2`) because the operator `+` sits *in between* operands `3` and `4`. Problem: computers hate ambiguity and parentheses!
- **Prefix (Polish):** Operator comes **before** operands -> `* + 3 4 2`
- **Postfix (Reverse Polish Notation / RPN):** Operator comes **after** operands -> `3 4 + 2 *` (needs ZERO parentheses!)

#### Algorithm A: Convert Infix to Postfix (Shunting-Yard Algorithm)
**Precedence rules:** `^` (3, highest) > `*`, `/` (2) > `+`, `-` (1).
**Step-by-Step Rules for each token:**
1. **Operand (letter/number):** Append directly to `output`.
2. **`(`:** Push onto `stack`.
3. **`)`:** Pop operators from `stack` into `output` until hitting `(`, then discard `(`.
4. **Operator `op` (`+ - * / ^`):** While top of `stack` is an operator with **`>=` precedence** than `op`, pop it into `output` (note: for right-associative `^`, use strict `>`), then push `op`.
5. **End of tokens:** Pop everything left in `stack` into `output`.

**Dry Run on `A + B * C - D`:**
| Token | Action | `stack` | `output` |
|---|---|---|---|
| `A` | Operand -> output | `[]` | `A` |
| `+` | Stack empty -> push `+` | `['+']` | `A` |
| `B` | Operand -> output | `['+']` | `A B` |
| `*` | `prec('*')=2 > prec('+')=1` -> push `*` | `['+', '*']` | `A B` |
| `C` | Operand -> output | `['+', '*']` | `A B C` |
| `-` | `prec('*')>=1` pop `*`; `prec('+')>=1` pop `+`; push `-` | `['-']` | `A B C * +` |
| `D` | Operand -> output | `['-']` | `A B C * + D` |
| End | Pop remaining `-` | `[]` | **`A B C * + D -`** |

```python
def infix_to_postfix(tokens):
    precedence = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
    stack = []
    output = []
    for tok in tokens:
        if tok.isalnum():
            output.append(tok)
        elif tok == "(":
            stack.append(tok)
        elif tok == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()  # Discard '('
        else:
            while (
                stack
                and stack[-1] != "("
                and precedence.get(stack[-1], 0) >= precedence[tok]
            ):
                output.append(stack.pop())
            stack.append(tok)
    while stack:
        output.append(stack.pop())
    return output
```

#### Algorithm B: Evaluate Postfix Expression (`3 4 + 2 *`)
Walk left to right:
- Number -> push onto `stack`.
- Operator -> pop **`b` first**, then **`a` second**, compute **`a op b`** (order matters for `-` and `/`!), and push result!
```python
def eval_postfix(tokens):
    stack = []
    for tok in tokens:
        if tok not in {"+", "-", "*", "/"}:
            stack.append(int(tok))
        else:
            b = stack.pop()   # Second operand popped first!
            a = stack.pop()   # First operand popped second!
            if tok == "+": stack.append(a + b)
            elif tok == "-": stack.append(a - b)
            elif tok == "*": stack.append(a * b)
            elif tok == "/": stack.append(int(a / b))  # Truncate toward zero
    return stack[0]
```

---

## Part 2: Queue — FIFO (First-In, First-Out)

### 1. What Is a Queue?
Like a ticket line at a movie theater:
- New people join at the **rear/back** (`enqueue`).
- The person at the **front** is served first (`dequeue`).

### Why `list.pop(0)` Is a Performance Disaster in Python
```text
Before pop(0): [ A | B | C | D | E ]
After  pop(0): [ B | C | D | E ]  <-- ALL remaining items shifted 1 index left! O(n)!
```
If you enqueue and dequeue `100,000` items using a Python `list`, total shifts = `100,000 * 100,000 / 2` = **5 billion steps**!
Instead, Python's `collections.deque` guarantees **`O(1)`** `append()` (rear) and **`O(1)`** `popleft()` (front)!

---

### 2. Circular Queue (Fixed-Capacity Ring Buffer — DSA-1 Module 4!)
In languages like C/C++ (or fixed-size hardware buffers), a simple array queue leaves dead wasted slots at the front every time `front` moves forward!
A **Circular Queue** wraps the indices around the end back to index `0` using the **modulo operator (`%`)**:
```text
      [ 0 ] <--- wraps around from 4 using (idx + 1) % 5!
    /       \
 [ 4 ]     [ 1 ]
   |         |
 [ 3 ] --- [ 2 ]
```
```python
class CircularQueue:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def enqueue(self, value):
        if self.is_full():
            return False
        rear = (self.front + self.size) % self.capacity   # Exact next free slot!
        self.data[rear] = value
        self.size += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        value = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity     # Wrap front cleanly!
        self.size -= 1
        return value
```
*(Keeping `self.size` separately makes empty vs full checks crystal clear without needing the confusing `(rear + 1) % cap == front` 1-wasted-slot trick!)*

---

### 3. Deque (Double-Ended Queue) & Monotonic Deque
A **Deque** supports `O(1)` `append`, `appendleft`, `pop`, and `popleft` at **BOTH ends**.
- **Use 1:** **Breadth-First Search (BFS)** & **Iterative BFS Flood Fill**.
- **Use 2 (Pro Pattern):** **Sliding Window Maximum (`O(n)`):** Keep indices in a deque in **decreasing value order**. Drop items from the front when they leave the window, and pop smaller useless elements from the back before pushing!

---

## 4. Direct Connection to Case Study No. 124 (Flood Fill!)
Look at how Stacks and Queues behave differently on the exact same `600 x 600` uniform image (`360,000` cells):
- **Call Stack (`recursive_dfs`):** Overflows at `1,000` frames -> **`RecursionError`**.
- **Explicit `list` Stack (`iterative_dfs`):** Avoids crash, but LIFO deep-diving piles up **`179,701` items** in RAM (`21.8 MB`, `1,177.5 ms`).
- **Explicit `deque` Queue (`iterative_bfs`):** FIFO wave expansion keeps max queue size to **`600` items** (`2.87 MB`, `805.2 ms`).
- **Scanline + Stack:** Stores horizontal run seeds instead of pixels -> **`1` item** (`2.85 MB`, **`81.9 ms`**)!

---

## 5. Viva Quick-Fire Questions (Modules 3 & 4)
1. **Q:** *Stack vs Queue — one-sentence difference and one real application each?*  
   **A:** Stack is LIFO (used in DFS, recursion, undo, expression parsing); Queue is FIFO (used in BFS, OS job scheduling, printer buffers).
2. **Q:** *Why convert Infix to Postfix in compilers/calculators?*  
   **A:** Postfix completely removes parentheses and precedence rules, allowing single-pass `O(n)` left-to-right evaluation with one stack.
3. **Q:** *In Circular Queue with array size `N`, how do you move `front` forward by 1?*  
   **A:** `front = (front + 1) % N`.
