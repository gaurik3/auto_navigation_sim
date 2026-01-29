"""
Main entry point for running the autonomous vehicle simulation
and visualizing trajectories.
"""

from simulation import run_multithreaded_simulation
from visualization import plot_trajectories

def main():
    # Run the multithreaded simulation
    chaser_positions, target_positions = run_multithreaded_simulation(sim_time=10.0, dt=0.1)

    # Visualize the trajectories
    plot_trajectories(chaser_positions, target_positions, save_path="output/trajectories.png")

if __name__ == "__main__":
    main()
