"""Magic UI components for spaday."""

import json
from pathlib import Path

from spaday import Component, ComponentPackage, ComponentSchema, PropertySchema

__version__ = "0.0.0"
__all__ = ["MagicAnimatedList", "MagicInteractiveHoverButton", "MagicNumberTicker", "package"]


class MagicNumberTicker(Component):
    tag = "magic-number-ticker"
    schema = ComponentSchema(
        tag=tag,
        class_name="MagicNumberTicker",
        props=(
            PropertySchema(name="value", kind="number"),
            PropertySchema(name="startValue", kind="number"),
            PropertySchema(name="direction", kind="enum", choices=("up", "down")),
            PropertySchema(name="delay", kind="number"),
            PropertySchema(name="decimalPlaces", kind="number"),
        ),
    )


class MagicInteractiveHoverButton(Component):
    tag = "magic-interactive-hover-button"
    schema = ComponentSchema(
        tag=tag,
        class_name="MagicInteractiveHoverButton",
        props=(
            PropertySchema(name="label", kind="string"),
            PropertySchema(name="disabled", kind="boolean"),
        ),
        events=("click",),
    )


class MagicAnimatedList(Component):
    tag = "magic-animated-list"
    schema = ComponentSchema(tag=tag, class_name="MagicAnimatedList", props=(PropertySchema(name="delay", kind="number"),), slots=("",))


registry = json.loads(Path(__file__).with_name("registry.json").read_text())
components: dict[str, type[Component]] = {
    component.tag.removeprefix("magic-"): component for component in (MagicNumberTicker, MagicInteractiveHoverButton, MagicAnimatedList)
}
for entry in registry:
    name = entry["name"]
    if name in components:
        continue
    suffix = {"magic-card": "Card", "text-3d-flip": "Text3DFlip", "floating-3d-particles": "Floating3DParticles", "iphone": "IPhone"}.get(
        name, "".join(word.capitalize() for word in name.split("-"))
    )
    class_name = f"Magic{suffix}"
    tag = f"magic-{name}"
    schema = ComponentSchema(
        tag=tag,
        class_name=class_name,
        summary=entry["title"],
        slots=tuple(entry.get("slots", ())),
        props=(PropertySchema(name="config", kind="json"),),
    )
    component = type(class_name, (Component,), {"__module__": __name__, "tag": tag, "schema": schema})
    globals()[class_name] = components[name] = component
    __all__.append(class_name)


def __getattr__(name: str) -> type[Component]:
    # Registry wrappers are available as ordinary imports.
    if name in __all__:
        return globals()[name]
    raise AttributeError(name)


package = ComponentPackage(
    name="magicui",
    assets_dir=Path(__file__).parent / "extension",
    assets=(("js", "index.js"),),
    components=tuple(components.values()),
)
