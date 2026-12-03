# Guide 04: Linked Lists — Basics to Advanced Algorithms
**Covers: DSA-1 Module 3 (Linked Lists) & DSA-2 Module 2 (Advanced Linked Lists)**

---

## 1. Linked List Basics (`Node`, Singly, Doubly, Circular)
Unlike arrays (stored in contiguous memory), a **Linked List** stores **Nodes** scattered in memory, connected by `next` pointers:
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```
- **Singly Linked List:** Each node has `val` and `next` (1-way traversal).
- **Doubly Linked List:** Each node has `val`, `prev`, and `next` (2-way traversal, `O(1)` deletion if you hold the node pointer).
- **Circular Linked List:** Last node's `next` points back to `head` instead of `None`.

**Array vs Linked List:**
- Array: `O(1)` random access (`arr[i]`), `O(n)` insert/delete in middle.
- Linked List: `O(n)` access (`head` walk), `O(1)` insert/delete at head (or given pointer).

---

## 2. Core Operations (Insert, Delete, Traverse)
```python
def traverse(head):
    curr = head
    while curr:
        print(curr.val, end=" -> ")
        curr = curr.next
    print("None")

def insert_at_head(head, val):
    return ListNode(val, head)  # O(1)

def delete_value(head, target):
    dummy = ListNode(0, head)   # Dummy node avoids special-casing head deletion!
    prev, curr = dummy, head
    while curr:
        if curr.val == target:
            prev.next = curr.next
            break
        prev, curr = curr, curr.next
    return dummy.next
```
> **Pro Trick:** Always use a `dummy = ListNode(0, head)` node when the head itself might change!

---

## 3. Fast & Slow Pointer Technique (Tortoise & Hare)

### A. Find Middle Node (`O(n)` time, `O(1)` space)
`slow` moves 1 step; `fast` moves 2 steps. When `fast` reaches the end, `slow` is at the middle!
```python
def find_middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### B. Floyd's Cycle Detection & Loop Removal (`O(n)` time, `O(1)` space)
1. **Detect Loop:** Move `slow` by 1, `fast` by 2. If there is a cycle, they MUST collide (`slow == fast`).
2. **Find Loop Start & Remove Loop:** Reset `slow = head`, keep `fast` at collision point, move BOTH by 1 step until `slow == fast` (that's the cycle entry!). To remove, walk until `ptr.next == loop_start` and set `ptr.next = None`.
```python
def detect_and_remove_loop(head):
    slow = fast = head
    has_cycle = False
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            has_cycle = True
            break
    if not has_cycle:
        return False

    # Find start of cycle
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    # Walk around cycle to find the node pointing back to `slow` (loop start)
    ptr = slow
    while ptr.next != slow:
        ptr = ptr.next
    ptr.next = None  # Loop removed!
    return True
```

### C. Delete Nth Node from End in One Pass (`O(n)` time, `O(1)` space)
Advance `fast` by `n` steps first, then move `slow` and `fast` together until `fast` hits the last node. Now `slow.next` is the node to delete!
```python
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
```

---

## 4. Reversal, Merging, Rotation & Deduplication

### A. Reverse Linked List (`O(n)` time, `O(1)` space)
```python
def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next   # 1. Save next node
        curr.next = prev  # 2. Reverse pointer
        prev = curr       # 3. Advance prev
        curr = nxt        # 4. Advance curr
    return prev
```

### B. Reverse Every K Nodes / Reverse in Groups (`O(n)` time, `O(1)` space)
```python
def reverse_k_group(head, k):
    dummy = ListNode(0, head)
    group_prev = dummy

    while True:
        # Check if k nodes remain
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next
        group_next = kth.next

        # Reverse the k nodes
        prev, curr = group_next, group_prev.next
        while curr != group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # Reconnect
        old_group_head = group_prev.next
        group_prev.next = kth
        group_prev = old_group_head
```

### C. Merge Two Sorted Lists (`O(n + m)` time, `O(1)` extra space)
```python
def merge_two_lists(l1, l2):
    dummy = tail = ListNode()
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next
```

### D. Rotate Linked List Right by `k` (`O(n)` time, `O(1)` space)
1. Find length `n` and tail node.
2. Connect `tail.next = head` (make it circular!).
3. `k = k % n`; walk `n - k` steps to the new tail, break the ring (`new_head = new_tail.next; new_tail.next = None`).

### E. Remove Duplicates from Sorted List (`O(n)` time, `O(1)` space)
```python
def remove_duplicates_sorted(head):
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head
```

---

## Viva Quick-Fire Questions
1. **Q:** *Why does Floyd's Tortoise & Hare guarantee finding the cycle start when resetting `slow = head`?*  
   **A:** Mathematically, the distance from `head` to the cycle entry equals `(multiple of cycle length) minus (offset from entry to meeting point)`, so moving both at speed 1 makes them meet right at the cycle entry!
2. **Q:** *Why do we use a `dummy` node?*  
   **A:** It eliminates edge-case `if` checks when deleting, inserting before, or reversing the `head` node.
