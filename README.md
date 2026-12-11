# spaday-magicui

[Magic UI](https://magicui.design) components for [spaday](https://github.com/1kbgz/spaday). Build Python pages with the 79 components in Magic UI’s public registry, including animated text, file trees, device previews, and backgrounds.

[![Build Status](https://github.com/1kbgz/spaday-magicui/actions/workflows/build.yaml/badge.svg)](https://github.com/1kbgz/spaday-magicui/actions/workflows/build.yaml)
[![License](https://img.shields.io/github/license/1kbgz/spaday-magicui)](LICENSE)

[![Magic UI component gallery](https://raw.githubusercontent.com/1kbgz/spaday-magicui/main/docs/img/preview.webp)](https://1kbgz.github.io/spaday-magicui/lite/?example=gallery)

```python
from spaday import SetField, element, lit
from spaday.backends.starlette import serve
from spaday_magicui import MagicInteractiveHoverButton, MagicNumberTicker, package

page = element(
    "main",
    MagicNumberTicker().bind("value", "count"),
    MagicInteractiveHoverButton(label="Show total").on("click", SetField("count", lit(420))),
)
app = serve(page, packages=[package], store={"count": 0})
```

See the [component reference](docs/src/components.md) for properties, timing units, and styling.

## Browser examples

- [Dispatch board](https://1kbgz.github.io/spaday-magicui/lite/) ([Python source](spaday_magicui/example.py))
- [Component gallery](https://1kbgz.github.io/spaday-magicui/lite/?example=gallery) ([Python source](spaday_magicui/gallery.py))

Both examples run Python in the browser with Pyodide. Choose a group in the gallery to render its components.

## Run the examples locally

With an active Python environment and pnpm installed, run `make develop build-js`. Start either ASGI app with its module command.

```sh
python -m spaday_magicui.example  # http://127.0.0.1:8121/
python -m spaday_magicui.gallery  # http://127.0.0.1:8122/
```

> [!NOTE]
> This library was generated using [copier](https://copier.readthedocs.io/en/stable/) from the [Base Python Project Template repository](https://github.com/python-project-templates/base).
