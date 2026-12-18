#!/usr/bin/env python
from __future__ import print_function
from __future__ import absolute_import

import time
import cProfile

from cachesim import CacheSimulator, Cache, MainMemory


def do_cprofile(func):
    """Originally from https://zapier.com/engineering/profiling-python-boss/"""
    def profiled_func(*args, **kwargs):
        profile = cProfile.Profile()
        try:
            profile.enable()
            result = func(*args, **kwargs)
            profile.disable()
            return result
        finally:
            profile.print_stats()
    return profiled_func


class Timer:
    """Measure wall-clock time of a with-block (time.perf_counter)."""
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        self.end = time.perf_counter()
        self.interval = self.end - self.start


def _build_hierarchy(l3_cfg, l2_cfg, l1_cfg):
    """Build an inclusive L1-L2-L3-MEM hierarchy; each cfg is (sets, ways, cl_size)."""
    l3 = Cache("L3", *l3_cfg, replacement_policy="LRU")
    l2 = Cache("L2", *l2_cfg, replacement_policy="LRU", store_to=l3, load_from=l3)
    l1 = Cache("L1", *l1_cfg, replacement_policy="LRU", store_to=l2, load_from=l2)
    mem = MainMemory("MEM", last_level_load=l3, last_level_store=l3)
    return CacheSimulator(l1, mem)


def _tiny_hierarchy():
    return _build_hierarchy((4, 8, 8), (4, 4, 8), (2, 4, 8))


def _large_hierarchy():
    return _build_hierarchy((4096, 1024, 8), (4096, 8, 8), (512, 8, 8))


class TimingTests:
    def time_load1000_tiny(self):
        mh = _tiny_hierarchy()

        with Timer() as t:
            mh.load(0, 1000)
        return t.interval

    def time_load10000_tiny(self):
        mh = _tiny_hierarchy()

        with Timer() as t:
            mh.load(0, 10000)
        return t.interval

    def time_load100000_tiny(self):
        mh = _tiny_hierarchy()

        with Timer() as t:
            mh.load(0, 100000)
        return t.interval

    def time_load100000_tiny_collisions(self):
        mh = _tiny_hierarchy()
        mh.load(0, 100000)

        with Timer() as t:
            mh.load(0, 100000)
        return t.interval

    @do_cprofile
    def time_load1000000(self):
        mh = _large_hierarchy()

        with Timer() as t:
            mh.load(0, 1000000)
        return t.interval

    def time_load1000000_collisions(self):
        mh = _large_hierarchy()
        mh.load(0, 1000000)

        with Timer() as t:
            mh.load(0, 1000000)
        return t.interval

    def run(self):
        print("{:>40} | {:<10}".format("Function", "Time (s)"))
        print("-"*40+" | "+"-"*10)
        for k, f in sorted(self.__class__.__dict__.items()):
            if k.startswith('time_'):
                ret = f(self)
                if ret is not None:
                    print("{:>40} | {:>10.4f}".format(k, ret))
                else:
                    print("{:>40} | {:>10}".format(k, "ERROR"))


if __name__ == '__main__':
    TimingTests().run()
