# Magic UI components

| Python component              | Properties                                                                                           | Interaction                                                                                                                                                    |
| ----------------------------- | ---------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `MagicNumberTicker`           | `value`, `startValue` (default 0), `direction` (`up` or `down`), `delay` in seconds, `decimalPlaces` | Animates when visible. Bind `value` to update a running ticker. In the down direction the animation ends at `startValue`.                                      |
| `MagicInteractiveHoverButton` | `label`, `disabled`                                                                                  | Attach a Spaday `click` handler. Supports mouse and keyboard activation.                                                                                       |
| `MagicAnimatedList`           | `delay` in milliseconds (default 1000)                                                               | Pass Spaday elements as positional children. Each child appears individually, with the newest visible item first. Nested controls retain their event bindings. |

Set `--magic-background`, `--magic-primary`, and `--magic-primary-foreground` on the button or an ancestor to change its background, hover fill, and hover text. The compiled Tailwind styles are scoped to each custom element.

## Registry components

Import a wrapper from `spaday_magicui` or look it up by its registry slug in `components`. The registry wrappers accept a `config` dictionary of JSON-compatible React props. Bind the dictionary to a store field to update it.

```python
from spaday_magicui import MagicWordRotate, components

cities = MagicWordRotate(config={"words": ["Albany", "Buffalo", "Rochester"]})
tree = components["file-tree"](config={"elements": [{"id": "dep", "name": "Departures.csv"}]})
```

Text components and buttons take their content as `config["text"]`. Cards, Lens, Blur Fade, Backlight, and Cool Mode also accept positional Spaday children. File Tree takes nested `elements` with `id`, `name`, and optional `children`. Terminal takes a list of strings in `lines`. Marquee, Dock, Orbiting Circles, and Bento Grid take `items`. Animated Beam takes labels or named slots for `from` and `to`. Dock and Orbiting Circles use the zero-based item index as the slot name. Their slot names depend on the supplied items.

Tweet Card accepts a tweet payload in `config["tweet"]` and uses the same renderer as the upstream server component. Client Tweet Card accepts `id` or an `apiUrl` that returns a JSON object with a `data` field. The gallery supplies sample data for both.

Browse the [live gallery](https://1kbgz.github.io/spaday-magicui/lite/?example=gallery) and its [Python source](https://github.com/1kbgz/spaday-magicui/blob/main/spaday_magicui/gallery.py) for the configuration of each component. The [upstream registry snapshot](https://github.com/magicuidesign/magicui/tree/56da040f33c58a697d7c39bff9ea1d5eb50646d3/apps/www/registry/magicui) is included under the [Magic UI license](../../LICENSE.magicui). Code Comparison falls back to plain text when syntax highlighting fails.
