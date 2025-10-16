from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.core.window import Window

Window.size = (400, 500)
Window.clearcolor = (0.95, 0.95, 0.95, 1)


class WeightConverterApp(App):
    def build(self):
        self.title = "Weight Converter"

        main_layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        # Title
        title_label = Label(
            text="Weight Converter", font_size=28, bold=True, color=(0, 0, 0, 1)
        )
        main_layout.add_widget(title_label)

        # Input field
        self.input_field = TextInput(
            hint_text="Enter weight value",
            font_size=20,
            size_hint=(1, None),
            height=50,
            multiline=False,
            halign="center",
            background_color=(1, 1, 1, 1),
        )
        main_layout.add_widget(self.input_field)

        # Unit selector
        self.unit_selector = Spinner(
            text="Select unit",
            values=("Kilogram", "Pound", "Ounce"),
            size_hint=(1, None),
            height=50,
            background_color=(0.3, 0.6, 1, 1),
            color=(1, 1, 1, 1),
            font_size=18,
        )
        main_layout.add_widget(self.unit_selector)

        # Convert button
        convert_btn = Button(
            text="Convert",
            font_size=20,
            size_hint=(1, None),
            height=55,
            background_color=(0.2, 0.7, 0.3, 1),
            color=(1, 1, 1, 1),
            on_press=self.convert_weight,
        )
        main_layout.add_widget(convert_btn)

        # Results
        self.result_label = Label(
            text="Converted values will appear here.",
            font_size=18,
            color=(0.2, 0.2, 0.2, 1),
        )
        main_layout.add_widget(self.result_label)

        return main_layout

    def convert_weight(self, instance):
        try:
            value = float(self.input_field.text)
            unit = self.unit_selector.text

            if unit == "Kilogram":
                gram = value * 1000
                pound = value * 2.20462
                ounce = value * 35.274
            elif unit == "Pound":
                gram = (value / 2.20462) * 1000
                pound = value
                ounce = value * 16
            elif unit == "Ounce":
                gram = (value / 35.274) * 1000
                pound = value / 16
                ounce = value
            else:
                self.result_label.text = "Please select a valid unit."
                return

            self.result_label.text = (
                f"[b]Results:[/b]\n"
                f"Gram: {gram:.2f}\n"
                f"Pound: {pound:.2f}\n"
                f"Ounce: {ounce:.2f}"
            )
        except ValueError:
            self.result_label.text = "Invalid input. Please enter a numeric value."


if __name__ == "__main__":
    WeightConverterApp().run()
