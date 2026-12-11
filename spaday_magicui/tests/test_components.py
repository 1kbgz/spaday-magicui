from spaday_magicui import MagicAnimatedList, MagicInteractiveHoverButton, MagicNumberTicker, components, package
from spaday_magicui.gallery import groups, page


def test_gallery_exercises_registered_components():
    def tags(node):
        if "tag" in node:
            yield node["tag"]
        for children in node.get("slots", {}).values():
            for child in children:
                yield from tags(child)

    names = [name for group in groups.values() for name in group.split()]
    assert len(names) == len(set(names)) == 79
    assert {component.tag for component in package.components} == {tag for tag in tags(page.to_node()) if tag.startswith("magic-")}


def test_list_preserves_interactive_python_children():
    node = MagicAnimatedList(MagicInteractiveHoverButton(label="Reset"), MagicNumberTicker(value=42), delay=100).to_node()
    assert [child["tag"] for child in node["slots"]["default"]] == ["magic-interactive-hover-button", "magic-number-ticker"]
    assert node["props"]["delay"] == {"Int": 100}


def test_catalog_reports_static_slots():
    for name, slots in {"animated-beam": ("from", "to"), "magic-card": ("",), "word-rotate": ()}.items():
        schema = components[name].schema
        assert schema is not None
        assert schema.slots == slots
