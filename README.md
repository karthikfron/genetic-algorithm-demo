# Genetic Algorithm Simple Demo

This project shows a very small and easy-to-understand Genetic Algorithm (GA) written in Python. The goal of the GA is to evolve numbers that get closer and closer to a target value.

## What is a Genetic Algorithm?

A Genetic Algorithm (GA) is an optimization technique inspired by natural evolution. Instead of solving a problem directly with formulas, a GA **evolves** solutions over time using concepts from biology.

### Where GA Came From

Genetic Algorithms were introduced by **John Holland** in the 1970s. The idea was to simulate Darwin's "survival of the fittest" to solve complex problems computers couldn't easily solve with normal math.

### Why GA is Useful

GAs are great when:

* The problem has too many possibilities to search one-by-one.
* There is no simple formula or gradient.
* You need a good enough solution, not a perfect one.
* Randomness + evolution can help escape bad solutions.

GAs are used in robotics, neural network training, game AI, scheduling, crypto, and even designing antennas used by NASA.

## How it Works

* A population of random numbers is created.
* Each number is scored based on how close it is to the target.
* The best numbers survive to the next generation.
* New numbers (children) are created by averaging two parents.
* Random mutations are applied to keep the search diverse.
* Over generations, the population evolves toward the target.

## Running the Script

Make sure you have Python installed.

Run the file using:

```
uv run app.py
```

Or, if using normal Python:

```
python app.py
```

## Files

* **app.py**: Main script containing the GA implementation.
* **README.md**: This file.

## Example Output

The script will print the best number from each generation.

## Requirements

This example uses only `numpy`, which can be installed using:

```
uv add numpy
```

This project is meant for learning purposes and keeps the algorithm extremely simple.
