from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import get_color_from_hex


class CalculatorApp(App):
    def build(self):
        Window.clearcolor = get_color_from_hex("#1E1E1E")  # dark background
        self.result = Label(
            text="",
            font_size=60,
            size_hint_y=0.4,
            color=get_color_from_hex("#FFFFFF"),
            halign="right",
            valign="center",
        )
        self.result.bind(size=self._update_text_alignment)

        main_layout = BoxLayout(orientation="vertical", padding=15, spacing=10)

        main_layout.add_widget(self.result)

        # Modern button palette
        button_layout = GridLayout(cols=4, spacing=10, size_hint_y=1.8)
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
        ]

        for row in buttons:
            for symbol in row:
                button = Button(
                    text=symbol,
                    background_normal="",
                    background_color=self._get_button_color(symbol),
                    font_size=28,
                    bold=True,
                    color=get_color_from_hex("#FFFFFF"),
                    border=(20, 20, 20, 20),
                )
                button.bind(on_press=self.on_button_press)
                button_layout.add_widget(button)

        clear_button = Button(
            text="Clear",
            background_normal="",
            background_color=get_color_from_hex("#E63946"),
            font_size=26,
            bold=True,
            size_hint_y=None,
            height=90,
            color=get_color_from_hex("#FFFFFF"),
        )
        clear_button.bind(on_press=self.clear_label)

        main_layout.add_widget(button_layout)
        main_layout.add_widget(clear_button)
        return main_layout

    def _get_button_color(self, symbol):
        """Give operators a different color for contrast."""
        if symbol in ["/", "*", "-", "+"]:
            return get_color_from_hex("#457B9D")  # blue tone
        elif symbol == "=":
            return get_color_from_hex("#2A9D8F")  # green tone
        else:
            return get_color_from_hex("#264653")  # dark tone

    def _update_text_alignment(self, instance, value):
        instance.text_size = (instance.width - 20, None)

    def on_button_press(self, instance):
        current = self.result.text
        button_text = instance.text

        if button_text == "=":
            try:
                self.result.text = str(eval(current))
            except Exception:
                self.result.text = "Error"
        else:
            self.result.text = current + button_text

    def clear_label(self, instance):
        self.result.text = ""


if __name__ == "__main__":
    CalculatorApp().run()
# A simple calculator app using Kivy with a modern UI design.
