from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.graphics import Rectangle
from filter import clothes_data
from outfit import outfit_data

Window.size = (360, 640)

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            self.bg = Rectangle(source="images/UI/bg.jpg", pos=self.pos, size=self.size)
        self.bind(size=self._update_bg, pos=self._update_bg)

        layout = BoxLayout(orientation="vertical", padding=[30, 80, 30, 80], spacing=25)

        title = Label(
            text="What2Wear",
            font_size="42sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(1, 0.2),
            halign="center",
            valign="middle"
        )
        title.bind(size=title.setter("text_size"))
        layout.add_widget(title)

        self.type_spinner = Spinner(
            text="Select Type",
            values=("Top", "Bottom"),
            size_hint=(1, 0.12),
            background_color=(0.85, 0.85, 0.85, 1),
            color=(0, 0, 0, 1)
        )
        layout.add_widget(self.type_spinner)

        self.color_spinner = Spinner(
            text="Select Color",
            values=("Black", "White", "Gray", "Blue", "Brown"),
            size_hint=(1, 0.12),
            background_color=(0.85, 0.85, 0.85, 1),
            color=(0, 0, 0, 1)
        )
        layout.add_widget(self.color_spinner)

        self.length_spinner = Spinner(
            text="Select Length",
            values=("Short", "Long"),
            size_hint=(1, 0.12),
            background_color=(0.85, 0.85, 0.85, 1),
            color=(0, 0, 0, 1)
        )
        layout.add_widget(self.length_spinner)

        show_btn = Button(
            text="Show Clothes",
            size_hint=(1, 0.18),
            background_color=(0.3, 0.3, 0.3, 0.8),
            color=(1, 1, 1, 1),
            font_size="18sp",
            bold=True,
            background_normal=""
        )
        show_btn.bind(on_release=self.show_clothes)
        layout.add_widget(show_btn)

        self.add_widget(layout)

    def _update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def show_clothes(self, instance):
        clothing_type = self.type_spinner.text.lower()
        color = self.color_spinner.text.lower()
        length = self.length_spinner.text.lower()
        if "select" in clothing_type or "select" in color or "select" in length:
            return
        matching = set(clothes_data.get(clothing_type, []))
        matching &= set(clothes_data.get(color, []))
        matching &= set(clothes_data.get(length, []))
        clothes_screen = self.manager.get_screen("clothes")
        if matching:
            clothes_screen.display_images(list(matching))
        else:
            clothes_screen.display_no_matches()
        self.manager.current = "clothes"


class ClothesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            self.bg = Rectangle(source="images/UI/bg.jpg", pos=self.pos, size=self.size)
        self.bind(size=self._update_bg, pos=self._update_bg)

        main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)
        self.scroll_layout = GridLayout(cols=2, spacing=15, size_hint_y=None, padding=10)
        self.scroll_layout.bind(minimum_height=self.scroll_layout.setter("height"))

        self.scroll = ScrollView(size_hint=(1, 0.9))
        self.scroll.add_widget(self.scroll_layout)
        main_layout.add_widget(self.scroll)

        back_btn = Button(
            text="Back",
            size_hint=(1, 0.1),
            background_color=(0.3, 0.3, 0.3, 0.8),
            color=(1, 1, 1, 1),
            font_size="16sp",
            bold=True,
            background_normal=""
        )
        back_btn.bind(on_release=self.go_back)
        main_layout.add_widget(back_btn)
        self.add_widget(main_layout)

    def _update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def go_back(self, instance):
        self.manager.current = "main"

    def display_images(self, image_paths):
        self.scroll_layout.clear_widgets()
        for img in image_paths:
            btn = Button(
                background_normal=f"images/clothes/{img}",
                background_down=f"images/clothes/{img}",
                size_hint_y=None,
                height=190,
                border=(10, 10, 10, 10)
            )
            btn.bind(on_release=lambda btn, img=img: self.open_outfits(img))
            self.scroll_layout.add_widget(btn)

    def display_no_matches(self):
        self.scroll_layout.clear_widgets()
        self.scroll_layout.add_widget(
            Label(
                text="No matches found!",
                font_size="20sp",
                color=(1, 1, 1, 1),
                size_hint_y=None,
                height=60
            )
        )

    def open_outfits(self, img_name):
        self.manager.get_screen("outfits").show_outfits(img_name)
        self.manager.current = "outfits"


class OutfitScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            self.bg = Rectangle(source="images/UI/bg.jpg", pos=self.pos, size=self.size)
        self.bind(size=self._update_bg, pos=self._update_bg)

        main_layout = BoxLayout(orientation="vertical", spacing=10, padding=10)
        self.scroll_layout = GridLayout(cols=1, spacing=15, size_hint_y=None, padding=10)
        self.scroll_layout.bind(minimum_height=self.scroll_layout.setter("height"))

        self.scroll = ScrollView(size_hint=(1, 0.9))
        self.scroll.add_widget(self.scroll_layout)
        main_layout.add_widget(self.scroll)

        back_btn = Button(
            text="Back to Clothes",
            size_hint=(1, 0.1),
            background_color=(0.3, 0.3, 0.3, 0.8),
            color=(1, 1, 1, 1),
            font_size="16sp",
            bold=True,
            background_normal=""
        )
        back_btn.bind(on_release=self.go_back)
        main_layout.add_widget(back_btn)
        self.add_widget(main_layout)

    def _update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def go_back(self, instance):
        self.manager.current = "clothes"

    def show_outfits(self, img_name):
        self.scroll_layout.clear_widgets()
        outfits = outfit_data.get(img_name, [])
        if not outfits:
            self.scroll_layout.add_widget(
                Label(
                    text="No outfits yet",
                    font_size="18sp",
                    color=(1, 1, 1, 1),
                    size_hint_y=None,
                    height=60
                )
            )
            return
        for outfit in outfits:
            self.scroll_layout.add_widget(Image(source=f"images/outfits/{outfit}", size_hint_y=None, height=330))


class ClosetApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MainScreen(name="main"))
        sm.add_widget(ClothesScreen(name="clothes"))
        sm.add_widget(OutfitScreen(name="outfits"))
        return sm


if __name__ == "__main__":
    ClosetApp().run()
