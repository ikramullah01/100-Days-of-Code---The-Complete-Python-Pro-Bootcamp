import turtle
import pandas as pd
from marker import Marker

screen = turtle.Screen()
score = 0
answered_states = []
screen.title(f"{score}/50 U.S. States Game")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
data = pd.read_csv("50_states.csv")

marker = Marker()
is_game_on = True

while is_game_on:
    answer_state = screen.textinput(f"{score}/50 Guess the State",
                                    "What's another State's name? ").title()
    if answer_state == "Exit":
        break
    s = data[data["state"] == answer_state]
    if not s.empty:
        if not answer_state in answered_states:
            marker.write_name(s.state.item(),s.x.item(),s.y.item())
            score += 1
            answered_states.append(s.state.item())


all_states_list = data["state"].to_list()
# missed_states = set(all_states_list) - set(answered_states)
missed_states = [state for state in all_states_list if state not in answered_states]
new_csv = {
    "Missed States": missed_states,
}
print(new_csv)
new_csv_data_frame = pd.DataFrame(new_csv)
new_csv_data_frame.to_csv("missed_states.csv")
