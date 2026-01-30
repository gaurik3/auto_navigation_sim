import threading
import time
from vector import Vector2D
from vehicles import Chaser, Target
from typing import List, Tuple

# Lock to avoid race conditions
lock = threading.Lock()

# it is used for updating the fuel, speed andthe position of the vehicles
def physics_thread(chaser: Chaser, target: Target, dt: float, running: threading.Event, chaser_positions: List[Vector2D], target_positions: List[Vector2D]):
    while running.is_set():
        with lock:
            chaser.update(dt)
            target.update(dt)
            
            chaser_positions.append(Vector2D(chaser.position.x, chaser.position.y))
            target_positions.append(Vector2D(target.position.x, target.position.y))

            if chaser.fuel <= 0 or target.fuel <= 0:                ## if the fuel finishes the simulation stops
                print("Simulation stopped: Fuel depleted.")
                running.clear()
                break
        time.sleep(dt)

# Decision thread: simple rule-based AI for Chaser
def decision_thread(chaser: Chaser, target: Target, dt: float, running: threading.Event):
    while running.is_set():
        with lock:
            # Delegate decision-making to the Chaser object
            chaser.decide_action(target.position)
        time.sleep(dt)

# takes the logs of the chaser vehicle in th form of an ASCII dashboard
def logging_thread(chaser: Chaser, target: Target, running: threading.Event):
    while running.is_set():
        with lock:
            dx = target.position.x - chaser.position.x
            dy = target.position.y - chaser.position.y
            distance = (dx**2 + dy**2) ** 0.5
            fuel_bar = "#" * int(chaser.fuel // 5) + "-" * int((100 - chaser.fuel) // 5)
            print(f"CHASER STATUS | Distance: {distance:.2f} | Fuel: [{fuel_bar}] | Speed: {chaser.speed:.2f}")
        time.sleep(0.5)

# starting the multithreaded simulation
def run_multithreaded_simulation(sim_time: float = 10.0, dt: float = 0.1) -> Tuple[List[Vector2D], List[Vector2D]]:
    chaser = Chaser(position=Vector2D(0, 0), velocity=Vector2D(1, 1), fuel=100, speed=1)
    target = Target(position=Vector2D(10, 10), velocity=Vector2D(1, 0), fuel=100, speed=1)

    # Lists to store trajectory
    chaser_positions: List[Vector2D] = []
    target_positions: List[Vector2D] = []

    # Event flag
    running = threading.Event()
    running.set()

    # Create threads
    t1 = threading.Thread(target=physics_thread, args=(chaser, target, dt, running, chaser_positions, target_positions))
    t2 = threading.Thread(target=decision_thread, args=(chaser, target, dt, running))
    t3 = threading.Thread(target=logging_thread, args=(chaser, target, running))

    # Start threads
    t1.start()
    t2.start()
    t3.start()

    # Run simulation for given time
    time.sleep(sim_time)
    running.clear()  # stop threads

    # Wait for threads to finish
    t1.join()
    t2.join()
    t3.join()

    print("Simulation finished.")
    return chaser_positions, target_positions

# Sample for testing
if __name__ == "__main__":
    chaser_positions, target_positions = run_multithreaded_simulation(sim_time=10, dt=0.1)
