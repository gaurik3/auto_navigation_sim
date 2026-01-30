from vector import Vector2D

MAX_SPEED = 10.0 #speed value
class Vehicle:
    def __init__(self, position: Vector2D, velocity: Vector2D, fuel: float, speed:float):
        self.position = position
        self.velocity = velocity
        self.fuel = fuel
        self.speed = speed
##define fuel as float
    @property
    def fuel(self) -> float:
        return self._fuel   
## fuel cannot be negative
    @fuel.setter
    def fuel(self, value: float) ->None:
        if value < 0:
            raise ValueError("Fuel cannot be negative.")
        self._fuel = value

## define speed
    @property
    def speed(self) -> float:
        return self._speed
## speed error handling
    @speed.setter
    def speed(self, value: float) -> None:
        if not (0 <= value <= MAX_SPEED):
            raise ValueError(f"Speed must be between 0 and {MAX_SPEED}.")
        self._speed = value
## updating position and fuel based on velocity and speed
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt             ## new position = old position + velocity * time(dt)(********)
        FUEL_CONSUMPTION_RATE = 1.5
        self.fuel = max(0, self.fuel - self.speed * dt * FUEL_CONSUMPTION_RATE)     

class Chaser(Vehicle):          ## chaser class using inheritance from vehicle
    def decide_action(self, target_position: Vector2D) -> None:
        direction = Vector2D(target_position.x - self.position.x, target_position.y - self.position.y)      ## pointing the direction of the target(**********)
        distance = (direction.x**2 + direction.y**2)**0.5                                                   ## euclidean distance formula

        # Adjust speed
        if distance > 5.0:
            self.speed = min(MAX_SPEED, self.speed + 0.5)           ## increases speed if farhter from target
        elif distance < 2.0:                            
            self.speed = max(0, self.speed - 0.5)                   ## decreases speed if closer to target

        
        if distance != 0:
            self.velocity = Vector2D(direction.x / distance * self.speed, direction.y / distance * self.speed)         
            ## coordinate of direction divided by distance gives unit vector and multiplied by speed gives velocity(**********)

class Target(Vehicle):          ## target class using inheritance from vehicle, does not move in a specific path, only in a straight line with constant speed
    def decide_action(self) -> None:
        pass

##sample case to test the classes
if __name__ == "__main__":
    chaser = Chaser(position=Vector2D(0,0), velocity=Vector2D(0,0), fuel=10, speed=1)
    target = Target(position=Vector2D(10,10), velocity=Vector2D(1,0), fuel=10, speed=1)

    dt = 0.1
    for step in range(5):
        chaser.decide_action(target.position)
        chaser.update(dt)
        target.update(dt)
        print(f"Step {step}: Chaser Pos={chaser.position}, Target Pos={target.position}, Chaser Speed={chaser.speed:.2f}")
