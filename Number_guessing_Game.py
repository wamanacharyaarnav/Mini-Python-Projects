import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.utils import get_color_from_hex
from kivy.core.window import Window


class NumberGuessingGame(App):
    def build(self):
        Window.clearcolor = get_color_from_hex("#1A1A1A")

        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0
        self.max_attempts = 10

        # Main Layout
        self.layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        # Title
        self.title_label = Label(
            text="🎯 Number Guessing Game 🎯",
            font_size=36,
            color=get_color_from_hex("#F1FAEE"),
            size_hint_y=0.3,
        )
        self.layout.add_widget(self.title_label)

        # Info Label
        self.info_label = Label(
            text="Guess a number between 1 and 100.\nYou have 10 attempts.",
            font_size=20,
            color=get_color_from_hex("#A8DADC"),
            halign="center",
            size_hint_y=0.3,
        )
        self.layout.add_widget(self.info_label)

        # Input box
        self.input_box = TextInput(
            hint_text="Enter your guess",
            multiline=False,
            font_size=24,
            size_hint_y=0.2,
            input_filter="int",
            halign="center",
        )
        self.layout.add_widget(self.input_box)

        # Submit button
        self.submit_button = Button(
            text="Guess!",
            font_size=26,
            background_normal="",
            background_color=get_color_from_hex("#457B9D"),
            color=get_color_from_hex("#FFFFFF"),
            size_hint_y=0.2,
        )
        self.submit_button.bind(on_press=self.check_guess)
        self.layout.add_widget(self.submit_button)

        # Result label
        self.result_label = Label(
            text="", font_size=22, color=get_color_from_hex("#F1FAEE"), size_hint_y=0.3
        )
        self.layout.add_widget(self.result_label)

        # Reset button
        self.reset_button = Button(
            text="Restart Game",
            font_size=22,
            background_normal="",
            background_color=get_color_from_hex("#E63946"),
            color=get_color_from_hex("#FFFFFF"),
            size_hint_y=0.2,
        )
        self.reset_button.bind(on_press=self.reset_game)
        self.layout.add_widget(self.reset_button)

        return self.layout

    def check_guess(self, instance):
        guess_text = self.input_box.text.strip()

        if not guess_text.isdigit():
            self.result_label.text = "Enter a valid number."
            return

        guess = int(guess_text)
        self.attempts += 1

        if guess < 1 or guess > 100:
            self.result_label.text = "Guess must be between 1 and 100."
            return

        if guess < self.number_to_guess:
            self.result_label.text = (
                f"Too low! Attempts left: {self.max_attempts - self.attempts}"
            )
        elif guess > self.number_to_guess:
            self.result_label.text = (
                f"Too high! Attempts left: {self.max_attempts - self.attempts}"
            )
        else:
            self.result_label.text = f"🎉 You guessed it in {self.attempts} attempts!"
            self.submit_button.disabled = True

        if self.attempts >= self.max_attempts and guess != self.number_to_guess:
            self.result_label.text = (
                f"😔 Out of attempts! Number was {self.number_to_guess}."
            )
            self.submit_button.disabled = True

        self.input_box.text = ""

    def reset_game(self, instance):
        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0
        self.result_label.text = ""
        self.submit_button.disabled = False
        self.input_box.text = ""
        self.info_label.text = (
            "Guess a number between 1 and 100.\nYou have 10 attempts."
        )


if __name__ == "__main__":
    NumberGuessingGame().run()
