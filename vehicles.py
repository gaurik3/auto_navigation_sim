from vector import Vector2D

MAX_SPEED = 10.0 #speed
class Vehicle:
    def __init__(self, position: Vector2D, velocity: Vector2D, fuel: float, speed:float):
        self.position = position
        self.velocity = velocity
        self.fuel = fuel
        self.speed = speed

    @property
    def fuel(self) -> float:
        return self._fuel   

    @fuel.setter
    def fuel(self, value: float) ->None:
        if value < 0:
            raise ValueError("Fuel cannot be negative.")
        self._fuel = value


    @property
    def speed(self) -> float:
        return self._speed

    @speed.setter
    def speed(self, value: float) -> None:
        if not (0 <= value <= MAX_SPEED):
            raise ValueError(f"Speed must be between 0 and {MAX_SPEED}.")
        self._speed = value

    def update(self, dt:float) -> None:
        self.position += self.velocity * dt
        self.fuel = max(0, self.fuel - self.speed * dt)     

class Chaser(Vehicle):
    def decide_action(self, target_position: Vector2D) -> None:
        """
        Simple rule-based logic:
        - Increase speed if far from target
        - Decrease speed if too close
        - Adjust velocity direction toward target
        """
        direction = Vector2D(target_position.x - self.position.x, target_position.y - self.position.y)
        distance = (direction.x**2 + direction.y**2)**0.5

        # Adjust speed
        if distance > 5.0:
            self.speed = min(MAX_SPEED, self.speed + 0.5)
        elif distance < 2.0:
            self.speed = max(0, self.speed - 0.5)

        # Normalize direction vector to set velocity
        if distance != 0:
            self.velocity = Vector2D(direction.x / distance * self.speed,
                                     direction.y / distance * self.speed)


class Target(Vehicle):
    def decide_action(self) -> None:
        """
        Simple movement logic:
        - For now, move straight or slightly random
        """
        # For simplicity, keep moving in current direction
        # You can add random changes later
        pass
    
if __name__ == "__main__":
    chaser = Chaser(position=Vector2D(0,0), velocity=Vector2D(0,0), fuel=10, speed=1)
    target = Target(position=Vector2D(10,10), velocity=Vector2D(1,0), fuel=10, speed=1)

    dt = 0.1
    for step in range(5):
        chaser.decide_action(target.position)
        chaser.update(dt)
        target.update(dt)
        print(f"Step {step}: Chaser Pos={chaser.position}, Target Pos={target.position}, Chaser Speed={chaser.speed:.2f}")
