
from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.metrics import dp

Window.clearcolor = get_color_from_hex("#87CEEB")


class DelaramGame(App):

    def build(self):
        self.sound_on = True
        self.score = 0

        root = FloatLayout()

        # Main game picture
        background = Image(
            source="ed828b3f677c2ade85290b9c00e0d5126ea81b99f3d7793ef5f76c2d808430c8.png",
            allow_stretch=True,
            keep_ratio=False
        )
        root.add_widget(background)

        # Start game button
        start = self.make_button(
            root, 0.62, 0.16, 0.36, 0.14,
            self.start_game
        )

        # Sound button
        self.make_button(
            root, 0.48, 0.02, 0.13, 0.12,
            self.toggle_sound
        )

        # Settings button
        self.make_button(
            root, 0.61, 0.02, 0.14, 0.12,
            self.settings
        )

        # Scores button
        self.make_button(
            root, 0.76, 0.02, 0.13, 0.12,
            self.show_score
        )

        # Exit button
        self.make_button(
            root, 0.90, 0.02, 0.09, 0.12,
            self.exit_game
        )

        return root

    def make_button(self, root, x, y, w, h, action):
        btn = Button(
            text="",
            background_normal="",
            background_color=(1, 1, 1, 0.01),
            size_hint=(w, h),
            pos_hint={"x": x, "y": y}
        )
        btn.bind(on_release=action)
        root.add_widget(btn)
        return btn

    def start_game(self, instance):
        layout = GridLayout(
            cols=2,
            spacing=dp(10),
            padding=dp(15)
        )

        animals = [
            "Cat", "Cow",
            "Sheep", "Chicken",
            "Dog", "Duck"
        ]

        popup = Popup(
            title="Delaram Animal World",
            content=layout,
            size_hint=(0.85, 0.65)
        )

        for animal in animals:
            btn = Button(
                text=animal,
                font_size="20sp"
            )
            btn.bind(
                on_release=lambda b, a=animal:
                self.choose_animal(a, popup)
            )
            layout.add_widget(btn)

        popup.open()

    def choose_animal(self, animal, popup):
        popup.dismiss()
        self.score += 1

        message = Label(
            text=animal + "\nGreat job!",
            font_size="25sp"
        )

        Popup(
            title="Animal Friend",
            content=message,
            size_hint=(0.7, 0.4)
        ).open()

    def toggle_sound(self, instance):
        self.sound_on = not self.sound_on

        status = "ON" if self.sound_on else "OFF"

        Popup(
            title="Sound Settings",
            content=Label(text="Sound: " + status),
            size_hint=(0.7, 0.35)
        ).open()

    def settings(self, instance):
        Popup(
            title="Settings",
            content=Label(
                text="Delaram Game\nAhangari Game"
            ),
            size_hint=(0.8, 0.4)
        ).open()

    def show_score(self, instance):
        Popup(
            title="My Score",
            content=Label(
                text="Your score: " + str(self.score)
            ),
            size_hint=(0.7, 0.35)
        ).open()

    def exit_game(self, instance):
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(10)
        )

        popup = Popup(
            title="Exit Game?",
            content=layout,
            size_hint=(0.75, 0.4)
        )

        layout.add_widget(
            Label(text="Do you want to exit?")
        )

        buttons = BoxLayout(spacing=dp(10))

        yes = Button(text="Yes")
        no = Button(text="No")

        yes.bind(on_release=lambda b: self.stop())
        no.bind(on_release=popup.dismiss)

        buttons.add_widget(yes)
        buttons.add_widget(no)
        layout.add_widget(buttons)

        popup.open()


DelaramGame().run()
