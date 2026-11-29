
def directions():
    steps = ["Move forward", "Move backward", "Turn Left", "Turn right"]
    return steps

def run_task1():
    display_steps = directions()
    for step in display_steps:
        print(step)


run_task1()
