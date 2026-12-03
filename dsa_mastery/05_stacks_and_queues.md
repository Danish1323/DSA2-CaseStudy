# Guide 05: Stacks & Queues (From Basics to Expression Evaluation & Flood Fill)
**Covers: DSA-1 Modules 3 (Stacks) & 4 (Queues)**

---

## 1. Stack — LIFO (Last-In, First-Out)
Think of a stack of dinner plates: you only add (`push`) or remove (`pop`) from the **top**.
- Core Operations (all **`O(1)`**):
  - `push` -> `stack.append(x)`
  - `pop` -> `stack.pop()`
  - `peek / top` -> `stack[-1]`
  - `isEmpty` -> `len(stack) == 0`

### Classic Stack Applications
1. **Function Call Stack & Undo/Redo**
2. **Valid Parentheses Check** (`()[]{}`)
3. **Expression Conversion & Evaluation (Infix -> Postfix -> Result)**
4. **Iterative DFS & Scanline Flood Fill** (used directly in our Case Study!)

### Application 1: Valid Parentheses (`O(n)` time, `O(n)` space)
```python
def is_valid_brackets(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0
```

### Application 2: Infix to Postfix Conversion & Evaluation
Computers love **Postfix** (Reverse Polish Notation, e.g., `3 4 + 2 *` instead of `(3 + 4) * 2`) because it needs **zero parentheses**!
```python
def infix_to_postfix(tokens):
    prec = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
    stack, out = [], []
    for tok in tokens:
        if tok.isalnum():
            out.append(tok)
        elif tok == "(":
            stack.append(tok)
        elif tok == ")":
            while stack and stack[-1] != "(":
                out.append(stack.pop())
            stack.pop()  # Discard '('
        else:
            while stack and stack[-1] != "(" and prec.get(stack[-1], 0) >= prec[tok]:
                out.append(stack.pop())
            stack.append(tok)
    while stack:
        out.append(stack.pop())
    return out

def eval_postfix(tokens):
    stack = []
    for tok in tokens:
        if tok not in "+-*/":
            stack.append(int(tok))
        else:
            b = stack.pop()
            a = stack.pop()
            if tok == "+": stack.append(a + b)
            elif tok == "-": stack.append(a - b)
            elif tok == "*": stack.append(a * b)
            elif tok == "/": stack.append(int(a / b))
    return stack[0]
```

---

## 2. Queue — FIFO (First-In, First-Out)
Think of a ticket queue: people join at the **rear** (`enqueue`) and leave from the **front** (`dequeue`).
- In Python: ALWAYS use `collections.deque`!
  - `enqueue` -> `q.append(x)` (`O(1)`)
  - `dequeue` -> `q.popleft()` (`O(1)`)
  - *(Why NOT `list.pop(0)`? Because `list.pop(0)` shifts every item left in `O(n)`!)*

### Queue Variations (Syllabus Topic!)
1. **Simple Queue:** Enqueue at rear, dequeue at front. (If implemented on a fixed array without wrapping, wasted empty slots accumulate at the front!)
2. **Circular Queue:** Wraps `rear = (rear + 1) % capacity` and `front = (front + 1) % capacity` so fixed array space is reused cleanly!
```python
class CircularQueue:
    def __init__(self, k):
        self.data = [None] * k
        self.cap = k
        self.front = 0
        self.size = 0

    def enqueue(self, val):
        if self.size == self.cap:
            return False  # Queue full
        rear = (self.front + self.size) % self.cap
        self.data[rear] = val
        self.size += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return None   # Queue empty
        val = self.data[self.front]
        self.front = (self.front + 1) % self.cap
        self.size -= 1
        return val
```
3. **Deque (Double-Ended Queue):** Allows `O(1)` insertion and deletion at **both** front and rear (`append`, `appendleft`, `pop`, `popleft`). Used for BFS and Sliding Window Maximum!

---

## Viva Quick-Fire Questions
1. **Q:** *How do you connect Stacks and Queues to your Flood Fill project?*  
   **A:** Replacing the recursive call stack with an explicit LIFO `list` Stack gives Iterative DFS, while replacing it with a FIFO `deque` Queue gives Iterative BFS—which kept our `600x600` uniform frontier at `600` instead of `179,701`!
2. **Q:** *Why do we need a Circular Queue in fixed-size arrays?*  
   **A:** A linear array queue wastes freed slots at the front after dequeues; modulo wraparound `(idx + 1) % cap` reuses those slots in `O(1)`.
