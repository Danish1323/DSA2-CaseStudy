# Guide 04: Linked Lists — Basics to Advanced Algorithms (Zero to Pro)
**Covers: DSA-1 Module 3 (Linked Lists) & DSA-2 Module 2 (Advanced Linked Lists)**

---

## 1. Linked Lists From Scratch (Zero-Confusion Pointer Model)

In an array `[10, 20, 30]`, elements sit side-by-side in RAM.
In a **Linked List**, each element lives inside a **Node** anywhere in RAM, holding a value (`val`) and a sticky-note address (`next`) pointing to the next Node:

```text
head
  |
  v
[ 10 | *-]---> [ 20 | *-]---> [ 30 | None ]
```

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

### The #1 Beginner Mistake With Pointers!
Suppose `curr = head`.
- Writing **`curr = curr.next`** ONLY moves your finger (`curr`) to the next box—it **DOES NOT** modify the list!
- Writing **`curr.next = ...`** actually **rewires the arrow** inside the Node in memory!
Always ask yourself: *"Am I moving my finger (`curr = ...`), or rewiring an arrow (`curr.next = ...`)?"*

### Three Types of Linked Lists (DSA-1 Module 3)
1. **Singly Linked List:** Each node has `(val, next)`. Forward traversal only.
2. **Doubly Linked List:** Each node has `(val, prev, next)`. Forward AND backward traversal; given a node reference `node`, deleting it takes **`O(1)`** (`node.prev.next = node.next; node.next.prev = node.prev`).
3. **Circular Linked List:** The last node's `next` points back to `head` instead of `None`! Useful for round-robin CPU scheduling or multiplayer turn loops.

### Array vs. Linked List Comparison
| Operation | Array (`list`) | Singly Linked List |
|---|---|---|
| Access `i`-th item | **`O(1)`** | `O(n)` (walk from `head`) |
| Insert/Delete at **Front** | `O(n)` (shift everyone) | **`O(1)`** |
| Insert/Delete in **Middle** (given pointer) | `O(n)` (shift) | **`O(1)`** |
| Memory overhead | Tiny | Extra `next` pointer per node; poor CPU cache locality |

---

## 2. Basic Linked List Operations + The `dummy` Node Superpower

```python
def traverse(head):
    curr = head
    vals = []
    while curr is not None:
        vals.append(str(curr.val))
        curr = curr.next          # Move finger forward
    return " -> ".join(vals) + " -> None"

def insert_at_head(head, val):
    return ListNode(val, head)    # New node points to old head -> new head!

def insert_at_tail(head, val):
    new_node = ListNode(val)
    if head is None:
        return new_node
    curr = head
    while curr.next is not None:  # Stop AT last node (not past it!)
        curr = curr.next
    curr.next = new_node
    return head

def delete_first_value(head, target):
    dummy = ListNode(0, head)     # Dummy sits right before head!
    prev, curr = dummy, head
    while curr is not None:
        if curr.val == target:
            prev.next = curr.next # Bypass curr!
            break
        prev = curr
        curr = curr.next
    return dummy.next             # Safely handles deleting the head node!
```
> **Why `dummy = ListNode(0, head)`?** Without a dummy node, deleting `head` needs an annoying separate `if head.val == target: return head.next` case. With `dummy`, `head` has a `prev` node too, so EVERY deletion uses the exact same `prev.next = curr.next` line!

---

## 3. Fast & Slow Pointer Technique (Tortoise & Hare)

Two fingers walk through the list at **different speeds** (or starting with a fixed gap):

### Problem A: Find Middle Node (`O(n)` time, `O(1)` space)
`slow` takes **1 step** (`slow = slow.next`); `fast` takes **2 steps** (`fast = fast.next.next`).
When `fast` hits the end, `slow` has walked half the distance -> **right at the middle!**
```python
def find_middle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow
```
- Odd length `[1, 2, 3, 4, 5]` -> returns `3`.
- Even length `[1, 2, 3, 4]` -> returns `3` (second middle). *(To get first middle `2`, start `fast = head.next`.)*

---

### Problem B: Floyd's Cycle Detection & Loop Removal (`O(n)` time, `O(1)` space)

**Question 1:** Does the linked list loop back on itself (cycle)?  
**Naive:** Store every visited node in a `set()` (`O(n)` space).  
**Floyd's Algorithm (`O(1)` space!):** Run `slow` (1 step) and `fast` (2 steps).
- If there is **no loop**, `fast` reaches `None`.
- If there **is a loop**, `fast` catches up to `slow` by 1 step every iteration inside the cycle—so they **MUST collide (`slow == fast`)**!

**Question 2:** Where does the loop *start*, and how do we **remove** the loop?
Suppose distance from `head` to loop entry is `L`, distance from loop entry to meeting point is `D`, and cycle circumference is `C`:
- `slow` walked `L + D`.
- `fast` walked `2(L + D) = L + D + k*C` (because `fast` lapped `slow` `k` times!).
- Subtracting: `L + D = k*C`, so **`L = k*C - D`!**
- **What does that mean?!** If you put `slow` back at `head` (distance `L` from entry) and keep `fast` at the meeting point (`D` steps past entry, meaning `C - D` steps short of entry), and move BOTH at **speed 1**, they arrive at the **exact loop entry node simultaneously**!

```python
def detect_and_remove_loop(head):
    if head is None:
        return False

    slow = fast = head
    has_cycle = False
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            has_cycle = True
            break

    if not has_cycle:
        return False

    # Step 2: Find the exact start of the cycle
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    # Step 3: Walk around the cycle to find the last node pointing back to `slow`
    ptr = slow
    while ptr.next != slow:
        ptr = ptr.next
    ptr.next = None   # Break the cycle cleanly!
    return True
```

---

### Problem C: Delete Nth Node From End in ONE Pass (`O(n)` time, `O(1)` space)
**Idea:** Create a ruler of fixed gap `n`!
1. Put both `slow` and `fast` at `dummy`.
2. Move `fast` forward **`n` steps** ahead of `slow`.
3. Now move BOTH `slow` and `fast` together until `fast.next` is `None` (meaning `fast` is on the very last node).
4. Because the gap stayed `n`, `slow` now sits **right before** the Nth-from-end node! Simply set `slow.next = slow.next.next`!

```python
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next is not None:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
```

---

## 4. Reversal, Grouping, Merging, Rotation & Deduplication

### A. Reverse a Linked List (`O(n)` time, `O(1)` space)
**Dry Run on `1 -> 2 -> 3 -> None`:**
Maintain 3 fingers: `prev = None`, `curr = 1`.
1. Save `nxt = curr.next` (`2`) — **NEVER lose the rest of the list before flipping the arrow!**
2. Flip arrow backward: `curr.next = prev` (`1 -> None`).
3. Shift both fingers right: `prev = curr` (`1`), `curr = nxt` (`2`).
Repeat until `curr is None`. `prev` is now the new head (`3 -> 2 -> 1 -> None`)!
```python
def reverse_list(head):
    prev = None
    curr = head
    while curr is not None:
        nxt = curr.next      # 1. Save next node
        curr.next = prev     # 2. Reverse pointer
        prev = curr          # 3. Advance prev
        curr = nxt           # 4. Advance curr
    return prev
```

---

### B. Reverse Every `K` Nodes / Reverse in Groups (`O(n)` time, `O(1)` space)
**Example:** `1 -> 2 -> 3 -> 4 -> 5`, `k = 2` -> **`2 -> 1 -> 4 -> 3 -> 5`** (last group `< k` stays untouched!).
```text
Before: group_prev -> [1 -> 2] -> group_next (3)
After:  group_prev -> [2 -> 1] -> group_next (3)
```
Look at the 4 careful steps for each group:
1. Walk `k` steps from `group_prev` to locate `kth`. If fewer than `k` nodes remain, return `dummy.next`.
2. Save `group_next = kth.next`.
3. Reverse the `k` nodes starting at `group_prev.next`, setting `prev = group_next` initially so the old group head (`1`) automatically connects to `group_next` (`3`)!
4. Reconnect `group_prev.next = kth` (`2`), then move `group_prev` to `old_group_head` (`1`) for the next group!

```python
def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy

    while True:
        # 1. Check if k nodes exist ahead
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if kth is None:
                return dummy.next

        group_next = kth.next

        # 2. Reverse k nodes cleanly
        prev = group_next
        curr = group_prev.next
        while curr != group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. Rewire group_prev and advance to the new tail of this reversed group
        old_group_head = group_prev.next
        group_prev.next = kth
        group_prev = old_group_head
```

---

### C. Merge Two Sorted Lists (`O(n + m)` time, `O(1)` extra space)
Just like the merge step of Merge Sort, except we rewire existing nodes instead of making a new list!
```python
def merge_two_lists(l1, l2):
    dummy = ListNode()
    tail = dummy
    while l1 is not None and l2 is not None:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 if l1 is not None else l2
    return dummy.next
```

---

### D. Rotate Linked List Right by `k` Places (`O(n)` time, `O(1)` space)
**Example:** `1 -> 2 -> 3 -> 4 -> 5`, `k = 2` -> `4 -> 5 -> 1 -> 2 -> 3`.
1. Find length `n` and `tail` node (`5`).
2. `k = k % n` (rotating a 5-node list by `7` is identical to rotating by `2`!). If `k == 0`, return `head`.
3. Form a ring temporarily: `tail.next = head`.
4. Walk `n - k - 1` steps from `head` to the **new tail** (`3`).
5. `new_head = new_tail.next` (`4`), break ring `new_tail.next = None`, return `new_head`.
```python
def rotate_right(head, k):
    if head is None or head.next is None or k == 0:
        return head
    n = 1
    tail = head
    while tail.next is not None:
        tail = tail.next
        n += 1

    k = k % n
    if k == 0:
        return head

    tail.next = head                  # Make circular
    new_tail = head
    for _ in range(n - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None              # Break circle
    return new_head
```

---

### E. Remove Duplicates from Sorted Linked List (`O(n)` time, `O(1)` space)
```python
def remove_duplicates_sorted(head):
    curr = head
    while curr is not None and curr.next is not None:
        if curr.val == curr.next.val:
            curr.next = curr.next.next   # Skip duplicate (don't advance curr yet!)
        else:
            curr = curr.next
    return head
```

---

## 5. Viva Quick-Fire Questions (DSA-2 Module 2)
1. **Q:** *Why don't we advance `curr` immediately inside `if curr.val == curr.next.val:` in `remove_duplicates_sorted`?*  
   **A:** Because there might be **3 or more** consecutive duplicates (`[1, 1, 1, 2]`). Staying on `curr` ensures all copies of `1` are skipped before moving forward.
2. **Q:** *Why is `dummy` node so helpful in Linked List problems?*  
   **A:** Whenever `head` itself might be deleted, reversed, or replaced, `dummy` acts as a permanent anchor before `head`, eliminating special-case `if` branches.
3. **Q:** *In Floyd's Cycle Detection, could `fast` jump right over `slow` without ever landing on the same node?*  
   **A:** Never! Because `fast` moves 2 steps and `slow` moves 1 step, the gap between them shrinks by **1** every iteration (`g -> g-1 -> ... -> 0`). You cannot skip `0` when stepping down by `1`!
