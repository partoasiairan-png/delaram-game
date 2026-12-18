
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#FFF0F5")


class DelaramGame(App):

    def build(self):
        self.root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=15
        )

        title = Label(
            text="🌸 دنیای دل‌آرام 🌸",
            font_size="30sp",
            color=get_color_from_hex("#D63384"),
            size_hint_y=0.2
        )
        self.root.add_widget(title)

        welcome = Label(
            text="سلام دل‌آرام کوچولو! ❤️",
            font_size="23sp",
            color=get_color_from_hex("#6A1B9A"),
            size_hint_y=0.15
        )
        self.root.add_widget(welcome)

        self.message = Label(
            text="روی حیوانات بزن و دوستشان شو!",
            font_size="20sp",
            color=get_color_from_hex("#333333"),
            size_hint_y=0.15
        )
        self.root.add_widget(self.message)

        animals = GridLayout(
            cols=2,
            spacing=12,
            size_hint_y=0.5
        )

        friends = [
            ("🐱 گربه", "میو میو!"),
            ("🐮 گاو", "ماااا!"),
            ("🐑 گوسفند", "بع بع!"),
            ("🐔 مرغ", "قدقد!"),
            ("🐶 سگ", "هاپ هاپ!"),
            ("🦆 اردک", "قارقار!")
        ]

        for name, sound in friends:
            btn = Button(
                text=name,
                font_size="27sp",
                background_normal="",
                background_color=get_color_from_hex("#FFB6C1"),
                color=get_color_from_hex("#4A154B")
            )
            btn.bind(
                on_release=lambda instance, s=sound:
                self.show_sound(s)
            )
            animals.add_widget(btn)

        self.root.add_widget(animals)

        brand = Label(
            text="Ahangari Game",
            font_size="16sp",
            color=get_color_from_hex("#8B5A2B"),
            size_hint_y=0.1
        )
        self.root.add_widget(brand)

        return self.root

    def show_sound(self, sound):
        self.message.text = "❤️ " + sound + " ❤️"


DelaramGame().run()
