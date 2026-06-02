"""Tests for the stack module."""

import pytest

from src.datastructs.stack import Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        assert s.pop() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty()
        s.push(42)
        assert not s.is_empty()

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty"):
            s.pop()

    def test_peek(self):
        s = Stack()
        s.push("a")
        s.push("b")
        assert s.peek() == "b"
        assert s.size() == 2  # peek should not remove

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty"):
            s.peek()

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty()
        assert s.size() == 0

    def test_to_list(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.to_list() == [1, 2, 3]

    def test_lifo_order(self):
        s = Stack()
        for i in range(5):
            s.push(i)
        for i in range(4, -1, -1):
            assert s.pop() == i
