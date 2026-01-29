# Autonomous Vehicle Simulation

This project simulates a chaser and target vehicle using a multithreaded Python simulation.
It demonstrates OOP design, threading, synchronization, visualization, and profiling.

## Project Structure
- vehicles.py – Vehicle base class, Chaser and Target logic
- vector.py – 2D vector math utilities
- simulation.py – Multithreaded simulation logic
- visualization.py – Trajectory plotting with Matplotlib
- profiler.py – Performance profiling using cProfile
- main.py – Entry point to run simulation and visualization

## How threads communicate with each other in the document:
        ### Physics Thread: It is used for updating positionsand fuel
        ### Decision Thread: It is used for calculating the directions and the speed of the chaser and the target 
        ### prints the position, fuel, direction, distance etc in the form of an ASCII format

    The threads share the Chaser and Target as Objects.
    They all use the values of their posittions and update them as the simulation works through.
    To avoid two or more threads modifying the values of them, a threading lock is used.

## One race condition that I avoided
        ### I used a thread lock which assures that no two threads have the access to the value of shared resources at once only the thread that has the lock can use the resources.
 
        ### This assures mutual exclusion and inconsistencies that can arise due to misinterpreted values


## Time Complexity for distance calculation 
        The time complexity for calculating the distance between the chaser and the target is a simple vector calculation these calculations are as follows:
                dx = target.position.x - chaser.position.x
                dy = target.position.y - chaser.position.y
                distance = (dx**2 + dy**2) ** 0.5
                Since the euclidian distance formula is used in all the distance calculations the time complexity is O(1).

        ### For all subtractions, additions, multiplications and divisions the time complexity is O(1)

        ### For the time taken by the program to execute is the same as the time alloted by the simulation to run in the code which is 10s. The simulation runs until the sleep function is executing for.
        
        ### The profiler's run time is 5s.        

        

## How to Run
```bash
"python main.py"
