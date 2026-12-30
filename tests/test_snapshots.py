from __future__ import annotations

from textual.app import App, ComposeResult
from textual_diff_view import DiffView

HELLO1 = """
def greet():
    print "Hello!"

greet()

# Heard joke once: Man goes to doctor.
# Says he's depressed.
# Says life seems harsh and cruel.
# Says he feels all alone in a threatening world where what lies ahead is vague and uncertain.
# Doctor says: 'Treatment is simple. Great clown Pagliacci is in town. Go and see him. That should pick you up.'
# Man bursts into tears. Says: 'But doctor... I am Pagliacci.

for n in range(10):
    print("Foo")
"""

HELLO2 = '''
def greet(name:str):
    """Greet anyone"""
    print(f"Hello, {name}!")

greet('Will')

# Heard joke once: Man goes to doctor.
# Says he's depressed.
# Says life seems harsh and cruel.
# Says he feels all alone in a threatening world where what lies ahead is vague and uncertain.
# Doctor says: 'Treatment is simple. Great clown Pagliacci is in town. Go and see him. That should pick you up.'
# Man bursts into tears. Says: 'But doctor... I am Pagliacci.

for n in range(10):
    print("Bar")
'''


class DiffApp(App[None]):
    def compose(self) -> ComposeResult:
        yield DiffView("hello1.py", "hello2.py", HELLO1, HELLO2)


async def _exercise_diff_view(
    *,
    split: bool = True,
    wrap: bool = False,
    annotations: bool = False,
    size: tuple[int, int] = (80, 24),
) -> None:
    app = DiffApp()
    async with app.run_test(size=size) as pilot:
        diff = app.query_one(DiffView)
        diff.split = split
        diff.wrap = wrap
        diff.annotations = annotations
        await pilot.pause()
        assert diff.region.width > 0 and diff.region.height > 0


async def test_diff_view_defaults() -> None:
    await _exercise_diff_view()


async def test_diff_view_unified() -> None:
    await _exercise_diff_view(split=False)


async def test_diff_view_annotations() -> None:
    await _exercise_diff_view(annotations=True)


async def test_diff_view_unified_annotations() -> None:
    await _exercise_diff_view(split=False, annotations=True)


async def test_diff_view_split_wrap() -> None:
    await _exercise_diff_view(split=True, wrap=True, size=(40, 24))


async def test_diff_view_split_wrap_annotations() -> None:
    await _exercise_diff_view(split=True, wrap=True, annotations=True, size=(40, 24))


async def test_diff_view_unified_wrap() -> None:
    await _exercise_diff_view(split=False, wrap=True, size=(20, 24))


async def test_diff_view_unified_wrap_annotations() -> None:
    await _exercise_diff_view(split=False, wrap=True, annotations=True, size=(20, 24))
