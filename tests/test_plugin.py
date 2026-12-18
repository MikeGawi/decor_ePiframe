import random
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image, ImageChops

from decor_ePiframe._plugin import BORDERS, BORDERS_DIR, FONT, Plugin, safe_area
from epiframe.plugins.base import PhotoFile
from epiframe.plugins.testing import MakePhoto, MakePlugin, MakeTile, check_plugin
from epiframe.processing.orientation import SafeMargins

ROOT = Path(__file__).resolve().parent.parent


def test_plugin(make_plugin: MakePlugin, make_tile: MakeTile) -> None:
    plugin = make_plugin()

    check_plugin(plugin, make_tile)
    assert isinstance(plugin, Plugin)


def test_every_border_has_its_image() -> None:
    assert sorted(path.stem for path in (ROOT / BORDERS_DIR).glob("*.png")) == sorted(
        BORDERS
    )
    assert (ROOT / FONT).is_file()


def image_of(photo: PhotoFile) -> Image.Image:
    with Image.open(photo.path) as image:
        return image.copy()


@pytest.mark.parametrize("display", ["epaper", "gray", "hdmi"])
def test_border_and_quote(
    make_plugin: MakePlugin, make_photo: MakePhoto, display: str
) -> None:
    photo = make_photo(display)
    before = image_of(photo)

    make_plugin(random_border="0", border="hearts", quotes="Hi").postprocess_photo(
        photo
    )

    after = image_of(photo)
    assert (after.size, after.mode) == (before.size, before.mode)  # black and white
    assert ImageChops.difference(after.convert("RGB"), before.convert("RGB")).getbbox()


def test_quote_drawn(make_plugin: MakePlugin, make_photo: MakePhoto) -> None:
    without, with_quote = make_photo("hdmi"), make_photo("hdmi")
    with_quote = PhotoFile(
        **{**with_quote.__dict__, "path": with_quote.path.with_name("q.bmp")}
    )
    image_of(without).save(with_quote.path)

    make_plugin(random_border="0", border="dots", quotes="").postprocess_photo(without)
    make_plugin(random_border="0", border="dots", quotes=";Hello;").postprocess_photo(
        with_quote
    )

    box = ImageChops.difference(image_of(without), image_of(with_quote)).getbbox()
    assert box is not None
    left, top, right, bottom = box
    x, y = BORDERS["dots"]
    assert left < x * 1024 < right  # around the place of the quote of the border
    assert top < y * 600 < bottom


def test_random_border(
    make_plugin: MakePlugin, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(random, "choice", lambda items: items[-1])
    drawn, chosen = make_plugin(random_border="1"), make_plugin(border="stars")
    chosen.config.set("random_border", "0")

    assert isinstance(drawn, Plugin)
    assert isinstance(chosen, Plugin)
    assert drawn.pick_border() == list(BORDERS)[-1]
    assert chosen.pick_border() == "stars"


@pytest.mark.parametrize("rotation", [90, 270])
def test_vertical_frame(
    make_plugin: MakePlugin, make_photo: MakePhoto, rotation: int
) -> None:
    photo = make_photo("hdmi", vertical=True)
    photo = PhotoFile(**{**photo.__dict__, "rotation": rotation})

    make_plugin(random_border="0", border="leaves").postprocess_photo(photo)

    assert image_of(photo).size == (1024, 600)  # stored turned again


def test_border_inside_the_safe_margins(
    make_plugin: MakePlugin, make_photo: MakePhoto
) -> None:
    photo = make_photo("hdmi", margins=SafeMargins(left=100, top=60))
    before = image_of(photo)

    make_plugin(random_border="0", border="grunge", quotes="").postprocess_photo(photo)

    box = ImageChops.difference(image_of(photo), before).getbbox()
    assert box is not None
    assert box[:2] >= (100, 60)


def test_safe_area_before_epiframe_2_2(tmp_path: Path) -> None:
    photo = SimpleNamespace(path=tmp_path / "photo.bmp")  # no margins

    assert safe_area(photo, (800, 480)) == (0, 0, 800, 480)  # type: ignore[arg-type]
