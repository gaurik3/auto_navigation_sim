from vector import Vector2D
from vehicles import Chaser, Target

def distance(a: Vector2D, b: Vector2D) -> float:
    """Compute Euclidean distance between two points."""
    return ((a.x - b.x)**2 + (a.y - b.y)**2) ** 0.5

def run_simulation(steps: int = 50, dt: float = 0.1) -> None:
    # Initialize vehicles
    chaser = Chaser(position=Vector2D(0, 0), velocity=Vector2D(0, 0), fuel=100.0, speed=1.0)
    target = Target(position=Vector2D(10, 10), velocity=Vector2D(1, 0), fuel=100.0, speed=1.0)

    # Simulation loop
    for step in range(steps):
        # Decision step
        chaser.decide_action(target.position)
        # target.decide_action()  # Optional: later add random moves

        # Physics update step
        chaser.update(dt)
        target.update(dt)

        # Compute distance
        dist = distance(chaser.position, target.position)

        # ASCII dashboard
        print(f"Step {step:02d} | Distance: {dist:.2f} | Chaser Pos: {chaser.position} | Target Pos: {target.position} | Chaser Fuel: {chaser.fuel:.1f}")

        # Stop simulation if fuel runs out
        if chaser.fuel <= 0 or target.fuel <= 0:
            print("Simulation stopped: Fuel depleted.")
            break

if __name__ == "__main__":
    run_simulation()
