# Decor_ePiframe

<img align="right" src="https://github.com/MikeGawi/decor_ePiframe/blob/master/assets/bord.gif" width="400">

<img src="https://raw.githubusercontent.com/MikeGawi/decor_ePiframe/badges/tests.svg" alt="tests"> <img src="https://raw.githubusercontent.com/MikeGawi/decor_ePiframe/badges/coverage.svg" alt="coverage"> <img src="https://raw.githubusercontent.com/MikeGawi/decor_ePiframe/badges/ruff.svg" alt="ruff"> <img src="https://raw.githubusercontent.com/MikeGawi/decor_ePiframe/badges/mypy.svg" alt="mypy"> <img src="https://raw.githubusercontent.com/MikeGawi/decor_ePiframe/badges/epiframe.svg" alt="ePiframe">

Displays decorative borders with quotes on [ePiframe](https://github.com/MikeGawi/ePiframe)

This plugin has been created with [ePiframe_plugin](https://github.com/MikeGawi/ePiframe_plugin) template.

Uses free images from [rawpixel](https://www.rawpixel.com/) and [Google Fonts](https://fonts.google.com/) font.

<br clear="right">

## Requirements

* [ePiframe](https://github.com/MikeGawi/ePiframe) 2.0 or newer (Plugin API v2). For ePiframe 1.x use the version
  of this plugin from before ePiframe 2.0.

## How it works

* The border is drawn over the photo converted for the display, with an optional random quote (semicolon separated list in `quotes`).
* Set `random_border=0` and pick `border` to always use the same one.
* With ePiframe 2.2 or newer the border and the quote fit inside the display safe margins (*Settings → Display → Calibrate display margins*), so a frame's mount doesn't hide them.

## Installation

On ePiframe 2.4 or newer: *Plugins - Install* in the WebUI, then restart the service (*Tools - Restart Service*).

By hand, on working ePiframe:

* Clone to ePiframe plugins path:
	```
	cd <ePiframe path>/plugins
	git clone https://github.com/MikeGawi/decor_ePiframe decor_ePiframe
	```

OR

* Download and extract:
	```
	cd <ePiframe path>/plugins
	wget -q https://github.com/MikeGawi/decor_ePiframe/archive/master.zip -O decor_ePiframe.zip
	unzip decor_ePiframe.zip
	mv decor_ePiframe-master decor_ePiframe
	rm decor_ePiframe.zip
	```

With the ePiframe DEB package the plugins folder is */var/lib/epiframe/plugins* (owned by the `epiframe` user:
`cd /var/lib/epiframe/plugins` and `sudo -u epiframe git clone ...`).

## Configuration

* Configure with the file [*config.cfg*](https://github.com/MikeGawi/decor_ePiframe/blob/master/config.cfg) inside *ePiframe_path/plugins/decor_ePiframe*

OR

* In ePiframe WebUI (if enabled) under *Plugins - Decor*

Check the configuration with `epiframe check-config` and restart the ePiframe service (*Tools - Restart Service*
in the WebUI or `sudo systemctl restart ePiframe`) to see the plugin in the WebUI.

The plugin folder name must stay a valid Python name (letters, digits, `_`), e.g. `decor_ePiframe`: ePiframe
skips plugins in folders with dashes or dots.

## Development

The tests run in the ePiframe environment (a checkout of ePiframe 2.4 or newer, set up with `uv sync`; the test
fixtures are in `epiframe.plugins.testing`):

```
cd <ePiframe checkout>/plugins
git clone https://github.com/MikeGawi/decor_ePiframe decor_ePiframe
cd decor_ePiframe
uv run --project ../.. ruff check . && uv run --project ../.. ruff format --check .
uv run --project ../.. pytest --cov
(cd .. && uv run --project .. mypy --config-file decor_ePiframe/pyproject.toml -p decor_ePiframe)
```

The [workflow](.github/workflows/plugin.yml) runs the same on every push and pull request (the shared workflow of
[ePiframe_plugin](https://github.com/MikeGawi/ePiframe_plugin/blob/master/docs/SETUP.md#ci-and-badges)) and keeps
the badges up to date.
