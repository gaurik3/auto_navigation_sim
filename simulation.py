import threading
import time
from vector import Vector2D
from vehicles import Chaser, Target

# Lock to avoid race conditions
lock = threading.Lock()

# Physics thread: updates positions and fuel
def physics_thread(chaser: Chaser, target: Target, dt: float, running: threading.Event):
    while running.is_set():
        with lock:
            chaser.update(dt)
            target.update(dt)
        time.sleep(dt)

# Decision thread: simple rule-based AI for Chaser
# Decision thread: simple rule-based AI for Chaser
def decision_thread(chaser: Chaser, target: Target, dt: float, running: threading.Event):
    while running.is_set():
        with lock:
            # Calculate distance to target
            dx = target.position.x - chaser.position.x
            dy = target.position.y - chaser.position.y
            distance = (dx**2 + dy**2) ** 0.5

            # Determine relative direction
            if dx > 0 and dy > 0:
                direction = "north east"
            elif dx > 0 and dy < 0:
                direction = "south east"
            elif dx < 0 and dy > 0:
                direction = "north west"
            elif dx < 0 and dy < 0:
                direction = "south west"
            elif dx > 0:
                direction = "east"
            elif dx < 0:
                direction = "west"
            elif dy > 0:
                direction = "north"
            elif dy < 0:
                direction = "south"
            else:
                direction = "here"

            # Decide speed
            if distance > 5.0:
                chaser.speed = min(chaser.speed + 0.5, 10.0)  # speed up
            elif distance < 2.0:
                chaser.speed = max(chaser.speed - 0.5, 0)     # slow down

            # Update direction (velocity) toward target
            if distance != 0:
                chaser.velocity.x = dx / distance * chaser.speed
                chaser.velocity.y = dy / distance * chaser.speed

            # Print telemetry for debugging / reference
            print(f"DECISION TELEMETRY | Distance: {distance:.2f} | Relative direction: {direction} | Speed: {chaser.speed:.2f}")
            
        time.sleep(dt)

# Logging / ASCII dashboard thread
def logging_thread(chaser: Chaser, target: Target, running: threading.Event):
    while running.is_set():
        with lock:
            dx = target.position.x - chaser.position.x
            dy = target.position.y - chaser.position.y
            distance = (dx**2 + dy**2) ** 0.5
            fuel_bar = "#" * int(chaser.fuel // 5) + "-" * int((100 - chaser.fuel) // 5)
            print(f"CHASER STATUS | Distance: {distance:.2f} | Fuel: [{fuel_bar}] | Speed: {chaser.speed:.2f}")
        time.sleep(0.5)

# Main function to run threads
if __name__ == "__main__":
    dt = 0.1  # timestep
    chaser = Chaser(position=Vector2D(0, 0), velocity=Vector2D(1, 1), fuel=100, speed=1)
    target = Target(position=Vector2D(10, 10), velocity=Vector2D(1, 0), fuel=100, speed=1)

    # Event flag to control threads
    running = threading.Event()
    running.set()

    # Create threads
    t1 = threading.Thread(target=physics_thread, args=(chaser, target, dt, running))
    t2 = threading.Thread(target=decision_thread, args=(chaser, target, dt, running))
    t3 = threading.Thread(target=logging_thread, args=(chaser, target, running))

    # Start threads
    t1.start()
    t2.start()
    t3.start()

    # Let simulation run for 10 seconds
    time.sleep(10)
    running.clear()  # signal threads to stop

    # Wait for threads to finish
    t1.join()
    t2.join()
    t3.join()

    print("Simulation finished.")
