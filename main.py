import turtle
import pandas

screen = turtle.Screen()
screen.title("India States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("29_states.csv")
all_states = data["state"].to_list()
guesses_states = []

while len(guesses_states) < 29:
    answer_state = screen.textinput(title=f"{len(guesses_states)}/29 States Correct", prompt="what's another state's name?").title()

    if answer_state == "Exit":
        missing_states = [state for state in all_states if state not in guesses_states]
        # missing_states = []
        # for state in all_states:
        #     if state not in guesses_states:
        #         missing_states.append(state)
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")

        break

    if answer_state in all_states:
        guesses_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(state_data["X"].item(), state_data["Y"].item())
        t.write(answer_state)

screen.exitonclick()