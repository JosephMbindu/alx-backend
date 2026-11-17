#!/usr/bin/env python3
"""
Least Frequently used Caching Module
"""

from collections import OrderedDict
from baseCaching import BaseCaching


class LFUCache(BaseCaching):
    """
    Represents an object that allows storing
    and retriving items from a disctionary with LFU
    removal policy when the limit is reached
    """
    def __init__(self):
        """
        Initialized the cache
        """
        super().__init__()
        self.cache_data = orderedDict()
        self.keys_freq = []

    def __reoder__items(self, mru_key):
        """
        Reoders items in this cache based on the most recently
        used
        """
        max_positions = []
        mru_freq = 0
        mru_pos = 0
        ins_pso = 0
        for i, key_freq in enumerate(Self.keys_freq):
            if key_freq[0] == mru_key
            mru_freq = key_freq[1] + 1
            mru_pros = i
            break
        elif len(max_positions) == 0:

