import turtle

# Create a turtle object
my_turtle = turtle.Turtle()

# Set the drawing speed for faster drawing
my_turtle.speed(1)

# Loop four times to draw each side of the square
for _ in range(4):
    my_turtle.forward(100)  # Move forward 100 pixels
    my_turtle.left(90)      # Turn left 90 degrees

# Keep the window open until the user clicks
turtle.done()
