
from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Line
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.core.window import Window
import math

Window.clearcolor = (0.01, 0.015, 0.04, 1)


class Reactor(Widget):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.angle = 0
        Clock.schedule_interval(self.animate, 1 / 30)

    def animate(self, dt):
        self.angle += 1.5
        self.canvas.clear()

        with self.canvas:
            x, y = self.center
            r = min(self.width, self.height) * 0.32

            Color(0, 0.8, 1, 0.12)
            Ellipse(pos=(x-r, y-r), size=(2*r, 2*r))

            Color(0, 0.8, 1, 1)
            Line(circle=(x, y, r), width=2)

            Color(0.1, 0.5, 1, 1)
            Line(circle=(x, y, r*0.7), width=2)

            for i in range(12):
                a = math.radians(self.angle + i*30)
                px = x + r*math.cos(a)
                py = y + r*math.sin(a)
                Color(0, 1, 1, 1)
                Ellipse(pos=(px-4, py-4), size=(8, 8))


class JarvisApp(App):

    def build(self):

        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.layout.add_widget(Label(
            text="[b]J.A.R.V.I.S[/b]",
            markup=True,
            font_size="34sp",
            color=(0, 0.85, 1, 1),
            size_hint_y=0.12
        ))

        self.layout.add_widget(Label(
            text="ULTIMATE V5 | ANDROID",
            color=(0.4, 0.8, 1, 1),
            size_hint_y=0.06
        ))

        self.layout.add_widget(Reactor(size_hint_y=0.42))

        self.status = Label(
            text="SYSTEME INITIALISE",
            color=(0, 1, 0.7, 1),
            font_size="17sp",
            size_hint_y=0.08
        )
        self.layout.add_widget(self.status)

        self.output = Label(
            text="Bonjour. Je suis JARVIS.",
            font_size="16sp",
            size_hint_y=0.12
        )
        self.layout.add_widget(self.output)

        self.mic = Button(
            text="ACTIVER LE MICROPHONE",
            background_color=(0, 0.3, 0.6, 1),
            size_hint_y=0.10
        )
        self.mic.bind(on_press=self.listen)
        self.layout.add_widget(self.mic)

        self.voice = Button(
            text="TESTER LA VOIX",
            background_color=(0, 0.2, 0.4, 1),
            size_hint_y=0.10
        )
        self.voice.bind(on_press=self.speak)
        self.layout.add_widget(self.voice)

        return self.layout

    def listen(self, instance):
        self.status.text = "MICROPHONE : INTEGRATION EN COURS"
        self.output.text = "Le service vocal Android sera connecte."

    def speak(self, instance):
        self.status.text = "VOIX : INTEGRATION EN COURS"
        self.output.text = "Le moteur vocal Android sera connecte."


if __name__ == "__main__":
    JarvisApp().run()
    
