from pathlib import Path

from kivy.app import App
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.properties import BooleanProperty, ColorProperty, NumericProperty, StringProperty
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.screenmanager import FadeTransition, Screen
from kivy.utils import platform
from kivy.core.window import Window

from engine.board import AlreadySelectedException
from engine.card import State
from engine.game import Game
from engine.utils import read_config


ROOT = Path(__file__).resolve().parent
GRID_SIZES = ("2×2", "2×3", "3×2", "3×4", "4×3", "4×4")


class Action(ButtonBehavior, BoxLayout):
    text = StringProperty()
    fill = ColorProperty("#6352CE")
    ink = ColorProperty("#FFFFFF")


class Tile(ButtonBehavior, FloatLayout):
    picture = StringProperty()
    face = StringProperty("hidden")
    fill = ColorProperty("#6352CE")
    reveal = NumericProperty(0)

    def refresh(self, state):
        if state.value == self.face:
            return
        self.face = state.value
        self.fill = {
            State.HIDDEN: "#6352CE",
            State.REVEALED: "#FFFCF6",
            State.MATCHED: "#C9EED9",
        }[state]
        Animation.cancel_all(self, "reveal")
        if state == State.REVEALED:
            self.reveal = 0
            Animation(reveal=1, duration=0.18, t="out_quad").start(self)
        else:
            self.reveal = int(state == State.MATCHED)


class GameScreen(Screen):
    moves = NumericProperty(0)
    pairs = NumericProperty(0)
    total_pairs = NumericProperty(0)
    rows = NumericProperty(4)
    cols = NumericProperty(4)
    waiting = BooleanProperty(False)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.pending_match = None

    def start(self, config):
        self.cancel_match()
        self.game = Game(config)
        board = self.game.board
        grid = self.ids.grid
        grid.clear_widgets()
        self.rows = len(board.board)
        self.cols = len(board.board[0])
        self.total_pairs = board.num_cards // 2
        self.tiles = {}
        for row in board.board:
            for card in row:
                tile = Tile(picture=App.get_running_app().art(card.symbol_path))
                tile.bind(on_release=lambda _, card=card: self.select(card))
                self.tiles[card.row, card.col] = tile
                grid.add_widget(tile)
        self.refresh()

    def select(self, card):
        if self.waiting or self.manager.current != self.name:
            return
        board = self.game.board
        try:
            board.select_card(card.row, card.col)
        except AlreadySelectedException:
            return
        if board.num_selected % 2 == 0:
            self.waiting = True
            self.pending_match = Clock.schedule_once(self.resolve_match, 1)
        self.refresh()

    def refresh(self):
        board = self.game.board
        self.moves = board.num_selected // 2
        self.pairs = board.matches // 2
        for row in board.board:
            for card in row:
                tile = self.tiles[card.row, card.col]
                tile.refresh(card.state)
                tile.disabled = self.waiting or card.state != State.HIDDEN

    def resolve_match(self, _dt):
        self.pending_match = None
        self.game.board.poll_card_match()
        self.waiting = False
        self.refresh()
        if self.game.is_finished():
            victory = self.manager.get_screen("victory")
            victory.moves = self.moves
            self.manager.current = victory.name

    def cancel_match(self):
        if self.pending_match is not None:
            self.pending_match.cancel()
            self.pending_match = None
        self.waiting = False

    def on_pre_leave(self, *_):
        self.cancel_match()


class VictoryScreen(Screen):
    moves = NumericProperty(0)
    celebration = NumericProperty(1)

    def on_pre_enter(self, *_):
        self.celebration = 0
        (Animation(celebration=1.12, duration=0.35, t="out_quad")
         + Animation(celebration=1, duration=0.22, t="out_quad")).start(self)

    def on_pre_leave(self, *_):
        Animation.cancel_all(self, "celebration")


class PikabooApp(App):
    music_on = BooleanProperty(True)
    grid_size = StringProperty()
    grid_sizes = GRID_SIZES

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.config_data = read_config(ROOT / "configs.json")
        grid = self.config_data["grid"]
        self.grid_size = f"{grid['rows']}×{grid['cols']}"

    def build(self):
        self.title = "Pikaboo"
        self.root.transition = FadeTransition(duration=0.18)
        self.music = SoundLoader.load(str(ROOT / "music" / "music.mp3"))
        if self.music is not None:
            self.music.loop = True
            self.music.volume = 0.35
        Window.bind(on_keyboard=self.back)
        return self.root

    def on_start(self):
        self.sync_music()

    def art(self, filename):
        directory = ROOT / self.config_data["assets"]["path"]
        original = directory / filename
        if original.suffix.lower() == ".webp":
            return str(directory / "png" / f"{original.stem}.png")
        return str(original)

    def play(self):
        rows, cols = map(int, self.grid_size.split("×"))
        config = {**self.config_data, "grid": {"rows": rows, "cols": cols}}
        self.root.get_screen("game").start(config)
        self.root.current = "game"

    def home(self):
        self.root.current = "home"

    def toggle_music(self):
        if self.music is not None:
            self.music_on = not self.music_on
            self.sync_music()

    def sync_music(self):
        if self.music is not None:
            if self.music_on:
                self.music.play()
            else:
                self.music.stop()

    def back(self, _window, key, *_):
        if key == 27 and self.root.current != "home":
            self.home()
            return True
        return False

    def on_pause(self):
        if self.music is not None:
            self.music.stop()
        return True

    def on_resume(self):
        self.sync_music()

    def on_stop(self):
        self.root.get_screen("game").cancel_match()
        if self.music is not None:
            self.music.stop()
        Window.unbind(on_keyboard=self.back)


if __name__ == "__main__":
    if platform == "win":
        Window.size = (400, 650)
    PikabooApp().run()
