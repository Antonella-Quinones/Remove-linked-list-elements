# Definition for singly-linked list node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def removeElements(head: ListNode, val: int) -> ListNode:
    """
    Removes all nodes from the linked list that have value equal to val
    and returns the new head.
    """

    # First, handle the case where the head itself needs to be removed
    while head is not None and head.val == val:
        head = head.next

    # Use a current pointer to walk through the list
    current = head

    # Traverse the list and remove matching nodes
    while current is not None and current.next is not None:
        if current.next.val == val:
            # Skip over the node with the matching value
            current.next = current.next.next
        else:
            current = current.next

    return head


# Helper function to build a linked list from a Python list
def build_linked_list(values):
    if not values:
        return None

    head = ListNode(values[0])
    current = head

    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next

    return head


# Helper function to print a linked list
def print_linked_list(head):
    current = head
    while current is not None:
        print(current.val, end=" -> ")
        current = current.next
    print("None")


# Test cases
if __name__ == "__main__":
    # Example test
    values = [1, 2, 6, 3, 4, 5, 6]
    val_to_remove = 6

    head = build_linked_list(values)
    print("Original list:")
    print_linked_list(head)

    head = removeElements(head, val_to_remove)
    print("After removing", val_to_remove, ":")
    print_linked_list(head)

    # Additional tests
    print("\nEdge case tests:")

    # Empty list
    print_linked_list(removeElements(None, 1))

    # All values removed
    head = build_linked_list([7, 7, 7])
    print_linked_list(removeElements(head, 7))

    # No values removed
    head = build_linked_list([1, 2, 3])
    print_linked_list(removeElements(head, 4))