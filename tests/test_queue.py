"""Tests for the queue module."""

import pytest

from src.datastructs.queue import Queue


class TestQueue:
    def test_enqueue_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.dequeue() == 1
        assert q.dequeue() == 2

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty"):
            q.dequeue()

    def test_front(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.front() == "a"

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty"):
            q.front()

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty()
        q.enqueue(1)
        assert not q.is_empty()

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty()
        assert q.size() == 0

    def test_to_list(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.to_list() == [1, 2, 3]

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        for i in range(5):
            assert q.dequeue() == i
