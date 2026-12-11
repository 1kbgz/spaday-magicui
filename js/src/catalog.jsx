import { adapters } from "./adapters.jsx";
import { Android } from "../registry/android";
import { AnimatedCircularProgressBar } from "../registry/animated-circular-progress-bar";
import { AnimatedGradientText } from "../registry/animated-gradient-text";
import { AnimatedGridPattern } from "../registry/animated-grid-pattern";
import { AnimatedShinyText } from "../registry/animated-shiny-text";
import { AnimatedThemeToggler } from "../registry/animated-theme-toggler";
import { AuroraText } from "../registry/aurora-text";
import { AvatarCircles } from "../registry/avatar-circles";
import { Backlight } from "../registry/backlight";
import { BlurFade } from "../registry/blur-fade";
import { BorderBeam } from "../registry/border-beam";
import { ClientTweetCard } from "../registry/client-tweet-card";
import { CodeComparison } from "../registry/code-comparison";
import { ComicText } from "../registry/comic-text";
import { CoolMode } from "../registry/cool-mode";
import { DiaTextReveal } from "../registry/dia-text-reveal";
import { Dither } from "../registry/dither";
import { DotPattern } from "../registry/dot-pattern";
import { DottedMap } from "../registry/dotted-map";
import { FlickeringGrid } from "../registry/flickering-grid";
import { Floating3DParticles } from "../registry/floating-3d-particles";
import { GlareHover } from "../registry/glare-hover";
import { Globe } from "../registry/globe";
import { GlyphMatrix } from "../registry/glyph-matrix";
import { GridPattern } from "../registry/grid-pattern";
import { HeroVideoDialog } from "../registry/hero-video-dialog";
import { HexagonPattern } from "../registry/hexagon-pattern";
import { Highlighter } from "../registry/highlighter";
import { HyperText } from "../registry/hyper-text";
import { IconCloud } from "../registry/icon-cloud";
import { InteractiveGridPattern } from "../registry/interactive-grid-pattern";
import { Iphone } from "../registry/iphone";
import { KineticText } from "../registry/kinetic-text";
import { Lens } from "../registry/lens";
import { LightRays } from "../registry/light-rays";
import { LineShadowText } from "../registry/line-shadow-text";
import { MagicCard } from "../registry/magic-card";
import { Marquee } from "../registry/marquee";
import { Meteors } from "../registry/meteors";
import { MorphingText } from "../registry/morphing-text";
import { NeonGradientCard } from "../registry/neon-gradient-card";
import { NoiseTexture } from "../registry/noise-texture";
import { Particles } from "../registry/particles";
import { PixelImage } from "../registry/pixel-image";
import { ProgressiveBlur } from "../registry/progressive-blur";
import { PulsatingButton } from "../registry/pulsating-button";
import { RainbowButton } from "../registry/rainbow-button";
import { RetroGrid } from "../registry/retro-grid";
import { Ripple } from "../registry/ripple";
import { RippleButton } from "../registry/ripple-button";
import { Safari } from "../registry/safari";
import { ScrollProgress } from "../registry/scroll-progress";
import { ShimmerButton } from "../registry/shimmer-button";
import { ShineBorder } from "../registry/shine-border";
import { ShinyButton } from "../registry/shiny-button";
import { SmoothCursor } from "../registry/smooth-cursor";
import { SparklesText } from "../registry/sparkles-text";
import { SpinningText } from "../registry/spinning-text";
import { StripedPattern } from "../registry/striped-pattern";
import Text3DFlip from "../registry/text-3d-flip";
import { TextAnimate } from "../registry/text-animate";
import { TextReveal } from "../registry/text-reveal";
import { TypingAnimation } from "../registry/typing-animation";
import { VideoText } from "../registry/video-text";
import { WarpBackground } from "../registry/warp-background";
import { WordRotate } from "../registry/word-rotate";

export const components = {
  ...adapters,
  android: Android,
  "animated-circular-progress-bar": AnimatedCircularProgressBar,
  "animated-gradient-text": ({ text = "", ...props }) => (
    <AnimatedGradientText {...props}>{text}</AnimatedGradientText>
  ),
  "animated-grid-pattern": AnimatedGridPattern,
  "animated-shiny-text": ({ text = "", ...props }) => (
    <AnimatedShinyText {...props}>{text}</AnimatedShinyText>
  ),
  "animated-theme-toggler": AnimatedThemeToggler,
  "aurora-text": ({ text = "", ...props }) => (
    <AuroraText {...props}>{text}</AuroraText>
  ),
  "avatar-circles": ({ avatarUrls, ...props }) => (
    <AvatarCircles {...props} avatarUrls={avatarUrls ?? []} />
  ),
  backlight: ({ text, ...props }) => (
    <Backlight {...props}>{text ?? <slot />}</Backlight>
  ),
  "blur-fade": ({ text, ...props }) => (
    <BlurFade {...props}>{text ?? <slot />}</BlurFade>
  ),
  "border-beam": BorderBeam,
  "client-tweet-card": ClientTweetCard,
  "code-comparison": CodeComparison,
  "comic-text": ({ text = "", ...props }) => (
    <ComicText {...props}>{text}</ComicText>
  ),
  "cool-mode": ({ text, ...props }) => (
    <CoolMode {...props}>{text ?? <slot />}</CoolMode>
  ),
  "dia-text-reveal": DiaTextReveal,
  dither: Dither,
  "dot-pattern": DotPattern,
  "dotted-map": DottedMap,
  "flickering-grid": FlickeringGrid,
  "floating-3d-particles": Floating3DParticles,
  "glare-hover": ({ text, ...props }) => (
    <GlareHover {...props}>{text ?? <slot />}</GlareHover>
  ),
  globe: Globe,
  "glyph-matrix": GlyphMatrix,
  "grid-pattern": GridPattern,
  "hero-video-dialog": HeroVideoDialog,
  "hexagon-pattern": HexagonPattern,
  highlighter: ({ text = "", ...props }) => (
    <span className="relative inline-block">
      <Highlighter {...props}>{text}</Highlighter>
    </span>
  ),
  "hyper-text": ({ text = "", ...props }) => (
    <HyperText {...props}>{text}</HyperText>
  ),
  "icon-cloud": IconCloud,
  "interactive-grid-pattern": InteractiveGridPattern,
  iphone: Iphone,
  "kinetic-text": ({ text, ...props }) => (
    <KineticText {...props} text={text ?? ""} />
  ),
  lens: ({ text, ...props }) => <Lens {...props}>{text ?? <slot />}</Lens>,
  "light-rays": LightRays,
  "line-shadow-text": ({ text = "", ...props }) => (
    <LineShadowText {...props}>{text}</LineShadowText>
  ),
  "magic-card": ({ text, ...props }) => (
    <MagicCard {...props}>{text ?? <slot />}</MagicCard>
  ),
  marquee: ({ items = [], ...props }) => (
    <Marquee {...props}>
      {items.map((item, i) => (
        <span key={i}>{item}</span>
      ))}
    </Marquee>
  ),
  meteors: Meteors,
  "morphing-text": (props) =>
    props.texts?.length ? <MorphingText {...props} /> : null,
  "neon-gradient-card": ({ text, ...props }) => (
    <NeonGradientCard {...props}>{text ?? <slot />}</NeonGradientCard>
  ),
  "noise-texture": NoiseTexture,
  particles: Particles,
  "pixel-image": PixelImage,
  "progressive-blur": ProgressiveBlur,
  "pulsating-button": ({ text = "", ...props }) => (
    <PulsatingButton {...props}>{text}</PulsatingButton>
  ),
  "rainbow-button": ({ text = "", ...props }) => (
    <RainbowButton {...props}>{text}</RainbowButton>
  ),
  "retro-grid": RetroGrid,
  ripple: Ripple,
  "ripple-button": ({ text = "", ...props }) => (
    <RippleButton {...props}>{text}</RippleButton>
  ),
  safari: Safari,
  "scroll-progress": ScrollProgress,
  "shimmer-button": ({ text = "", ...props }) => (
    <ShimmerButton {...props}>{text}</ShimmerButton>
  ),
  "shine-border": ShineBorder,
  "shiny-button": ({ text = "", ...props }) => (
    <ShinyButton {...props}>{text}</ShinyButton>
  ),
  "smooth-cursor": SmoothCursor,
  "sparkles-text": ({ text = "", ...props }) => (
    <SparklesText {...props}>{text}</SparklesText>
  ),
  "spinning-text": ({ text = "", ...props }) => (
    <SpinningText {...props}>{text}</SpinningText>
  ),
  "striped-pattern": StripedPattern,
  "text-3d-flip": ({ text = "", ...props }) => (
    <Text3DFlip {...props}>{text}</Text3DFlip>
  ),
  "text-animate": ({ text = "", ...props }) => (
    <TextAnimate {...props}>{text}</TextAnimate>
  ),
  "text-reveal": ({ text = "", ...props }) => (
    <TextReveal {...props}>{text}</TextReveal>
  ),
  "typing-animation": ({ text = "", ...props }) => (
    <TypingAnimation {...props}>{text}</TypingAnimation>
  ),
  "video-text": ({ text = "", ...props }) => (
    <VideoText {...props}>{text}</VideoText>
  ),
  "warp-background": ({ text, ...props }) => (
    <WarpBackground {...props}>{text ?? <slot />}</WarpBackground>
  ),
  "word-rotate": (props) =>
    props.words?.length ? <WordRotate {...props} /> : null,
};
