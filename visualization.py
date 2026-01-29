"""
Module for visualizing vehicle trajectories using Matplotlib.
"""
import matplotlib.pyplot as plt
from vector import Vector2D
from typing import List

def plot_trajectories(chaser_positions: List[Vector2D], target_positions: List[Vector2D], save_path: str = "output/trajectories.png") -> None:
    """
    Plot trajectories of Chaser and Target using Matplotlib.

    Args:
        chaser_positions: List of Vector2D positions of Chaser.
        target_positions: List of Vector2D positions of Target.
        save_path: File path to save the plot.
    """
    # Extract x and y coordinates
    chaser_x = [pos.x for pos in chaser_positions]
    chaser_y = [pos.y for pos in chaser_positions]

    target_x = [pos.x for pos in target_positions]
    target_y = [pos.y for pos in target_positions]

    # Create plot
    plt.figure(figsize=(8, 6))
    plt.plot(chaser_x, chaser_y, label="Chaser", color="blue", marker='o', markersize=3)
    plt.plot(target_x, target_y, label="Target", color="red", marker='x', markersize=3)

    # Mark start and end points
    plt.scatter(chaser_x[0], chaser_y[0], color="blue", s=100, marker='o', label="Chaser Start")
    plt.scatter(chaser_x[-1], chaser_y[-1], color="blue", s=100, marker='s', label="Chaser End")

    plt.scatter(target_x[0], target_y[0], color="red", s=100, marker='o', label="Target Start")
    plt.scatter(target_x[-1], target_y[-1], color="red", s=100, marker='s', label="Target End")

    # Labels and legend
    plt.title("Vehicle Trajectories")
    plt.xlabel("X Position")
    plt.ylabel("Y Position")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    # Save the figure
    plt.savefig(save_path)
    print(f"Trajectory plot saved to {save_path}")
    plt.show()

    plt.plot([0, 1, 2], [0, 1, 4])
plt.title("Test Plot")
plt.show()
