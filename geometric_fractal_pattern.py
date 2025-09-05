import turtle

# Function to draw a fractal for a single side of the shape
def draw_fractal(side_length, depth):
    if depth == 0:
        turtle.forward(side_length)
    else:
        # Divide the edge into 3 equal parts and apply transformations
        draw_fractal(side_length / 3, depth - 1)
        turtle.left(60)
        draw_fractal(side_length / 3, depth - 1)
        turtle.right(120)
        draw_fractal(side_length / 3, depth - 1)
        turtle.left(60)
        draw_fractal(side_length / 3, depth - 1)

# Function to draw the full fractal pattern (for the polygon)
def draw_pattern(sides, side_length, depth):
    for _ in range(sides):
        draw_fractal(side_length, depth)
        turtle.left(360 / sides)  # Turn the turtle to draw the next side

# Function to setup and initiate the drawing process
def main():
    turtle.speed(0)
    turtle.penup()
    turtle.goto(-200, 100)  # Start position for the drawing
    turtle.pendown()

    num_sides = int(input("Enter the number of sides (e.g., 4): "))
    side_length = int(input("Enter the side length (e.g., 300): "))
    recursion_depth = int(input("Enter the recursion depth (e.g., 3): "))

    draw_pattern(num_sides, side_length, recursion_depth)
    
    turtle.done()

# Start the program
if __name__ == "__main__":
    main()
