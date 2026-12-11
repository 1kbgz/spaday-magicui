import { useLayoutEffect, useRef, useState } from "react";
import { AnimatedList } from "../registry/animated-list";
import { InteractiveHoverButton } from "../registry/interactive-hover-button";
import { NumberTicker } from "../registry/number-ticker";
import css from "../dist/styles.css";
import { defineReactElement } from "./react-element.js";

const stylesheet = new CSSStyleSheet();
stylesheet.replaceSync(css);
// @property registration is document-scoped. Supply Tailwind's initial values
// in its lowest-priority layer so gradients and transforms work in shadow DOM.
const defaults = Array.from(stylesheet.cssRules)
  .filter((rule) => rule.name?.startsWith("--tw-") && rule.initialValue)
  .map((rule) => `${rule.name}:${rule.initialValue}`)
  .join(";");
stylesheet.insertRule(
  `@layer properties { *, ::before, ::after { ${defaults} } }`,
  stylesheet.cssRules.length,
);

defineReactElement(
  "magic-number-ticker",
  ["value", "startValue", "direction", "delay", "decimalPlaces"],
  ({ value = 0, ...props }) => <NumberTicker value={value} {...props} />,
  stylesheet,
);

defineReactElement(
  "magic-interactive-hover-button",
  ["label", "disabled"],
  ({ label, disabled }) => (
    <InteractiveHoverButton
      type="button"
      disabled={disabled}
      aria-label={label}
    >
      {label}
    </InteractiveHoverButton>
  ),
  stylesheet,
);

function SlottedList({ host, delay }) {
  const [entries, setEntries] = useState([]);
  const keys = useRef(new WeakMap());
  const nextKey = useRef(0);
  useLayoutEffect(() => {
    const update = () => {
      const nodes = Array.from(host.childNodes).filter(
        (node) =>
          node.nodeType === Node.ELEMENT_NODE ||
          (node.nodeType === Node.TEXT_NODE && node.textContent.trim()),
      );
      setEntries(
        nodes.map((node) => {
          if (!keys.current.has(node))
            keys.current.set(node, nextKey.current++);
          return { node, key: keys.current.get(node) };
        }),
      );
    };
    const observer = new MutationObserver(update);
    observer.observe(host, { childList: true });
    update();
    return () => observer.disconnect();
  }, [host]);
  return (
    <AnimatedList delay={delay}>
      {entries.map(({ node, key }) => (
        <slot
          key={key}
          ref={(slot) => {
            if (slot) slot.assign(node);
          }}
        />
      ))}
    </AnimatedList>
  );
}
defineReactElement(
  "magic-animated-list",
  ["delay"],
  (props, host) => <SlottedList host={host} {...props} />,
  stylesheet,
  "manual",
);

import { components } from "./catalog.jsx";

for (const [name, Component] of Object.entries(components)) {
  defineReactElement(
    `magic-${name}`,
    ["config"],
    ({ config = {} }) => <Component {...config} />,
    stylesheet,
  );
}
