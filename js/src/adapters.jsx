import { useRef } from "react";
import { Box } from "lucide-react";
import { AnimatedBeam } from "../registry/animated-beam";
import { BentoCard, BentoGrid } from "../registry/bento-grid";
import { ClientTweetCard } from "../registry/client-tweet-card";
import { Confetti, ConfettiButton } from "../registry/confetti";
import { Dock, DockIcon } from "../registry/dock";
import { File, Folder, Tree } from "../registry/file-tree";
import { OrbitingCircles } from "../registry/orbiting-circles";
import { Pointer } from "../registry/pointer";
import {
  ScrollVelocityContainer,
  ScrollVelocityRow,
} from "../registry/scroll-based-velocity";
import { Terminal, TypingAnimation } from "../registry/terminal";
import { MagicTweet } from "../registry/tweet-card";

export function Beam({ from = "", to = "", ...props }) {
  const containerRef = useRef(null);
  const fromRef = useRef(null);
  const toRef = useRef(null);
  return (
    <div className="beam" ref={containerRef}>
      <span ref={fromRef}>
        <slot name="from">{from}</slot>
      </span>
      <span ref={toRef}>
        <slot name="to">{to}</slot>
      </span>
      <AnimatedBeam
        {...props}
        containerRef={containerRef}
        fromRef={fromRef}
        toRef={toRef}
      />
    </div>
  );
}

function fileNodes(entries) {
  return entries.map(({ id, name, children }) =>
    children ? (
      <Folder key={id} value={id} element={name}>
        {fileNodes(children)}
      </Folder>
    ) : (
      <File key={id} value={id}>
        {name}
      </File>
    ),
  );
}

export const adapters = {
  "animated-beam": Beam,
  "bento-grid": ({ items = [], ...props }) => (
    <BentoGrid {...props}>
      {items.map((item) => (
        <BentoCard key={item.name} Icon={Box} {...item} />
      ))}
      <slot />
    </BentoGrid>
  ),
  confetti: ({ label, ...props }) => (
    <Confetti {...props}>
      {label && <ConfettiButton>{label}</ConfettiButton>}
    </Confetti>
  ),
  dock: ({ items = [], ...props }) => (
    <Dock {...props}>
      {items.map((item, i) => (
        <DockIcon key={i}>
          <slot name={String(i)}>{item}</slot>
        </DockIcon>
      ))}
    </Dock>
  ),
  "file-tree": ({ elements = [], ...props }) => (
    <Tree {...props} elements={elements}>
      {fileNodes(elements)}
    </Tree>
  ),
  "orbiting-circles": ({ items = [], ...props }) => (
    <div className="orbit">
      <OrbitingCircles {...props}>
        {items.map((item, i) => (
          <slot key={i} name={String(i)}>
            {item}
          </slot>
        ))}
      </OrbitingCircles>
    </div>
  ),
  pointer: ({ label, ...props }) => (
    <div className="pointer-area">
      <slot>{label}</slot>
      <Pointer {...props} />
    </div>
  ),
  "scroll-based-velocity": ({ text, ...props }) => (
    <ScrollVelocityContainer>
      <ScrollVelocityRow {...props}>{text}</ScrollVelocityRow>
    </ScrollVelocityContainer>
  ),
  terminal: ({ lines = [], ...props }) => (
    <Terminal {...props}>
      {lines.map((line, i) => (
        <TypingAnimation key={i}>{line}</TypingAnimation>
      ))}
    </Terminal>
  ),
  // The server-only TweetCard fetches data before rendering MagicTweet. Accept that payload directly in the browser.
  "tweet-card": ({ tweet, ...props }) =>
    tweet ? (
      <MagicTweet tweet={tweet} {...props} />
    ) : (
      <ClientTweetCard {...props} />
    ),
};
