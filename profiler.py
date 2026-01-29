"""
Profiler script for analyzing the performance of the simulation.
"""

import cProfile
from simulation import run_multithreaded_simulation

def profile_simulation():
    """
    Runs the simulation with cProfile to collect performance statistics.
    """
    profiler = cProfile.Profile()
    profiler.enable()

    # Run simulation for profiling
    run_multithreaded_simulation(sim_time=5.0, dt=0.1)  # shorter time for profiling

    profiler.disable()
    profiler.print_stats(sort="cumtime")  # Sort by cumulative time

if __name__ == "__main__":
    profile_simulation()
