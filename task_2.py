import turtle


def koch_curve(t: turtle.Turtle, length: float, recursion_level: int) -> None:
    """
    Draws a Koch curve segment recursively.
    """
    if recursion_level == 0:
        t.forward(length)
    else:
        koch_curve(t, length / 3, recursion_level - 1)
        t.left(60)
        koch_curve(t, length / 3, recursion_level - 1)
        t.right(120)
        koch_curve(t, length / 3, recursion_level - 1)
        t.left(60)
        koch_curve(t, length / 3, recursion_level - 1)


def draw_koch_snowflake(length: float, recursion_level: int) -> None:
    """
    Draws a Koch snowflake with the given side length and recursion level.
    """
    t: turtle.Turtle = turtle.Turtle()
    t.speed(0)
    for _ in range(3):
        koch_curve(t, length, recursion_level)
        t.right(120)
    turtle.done()


if __name__ == "__main__":
    user_level: int = int(input("Enter recursion level (e.g., 3): "))
    draw_koch_snowflake(300, user_level)
