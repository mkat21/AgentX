"""Art style taxonomy, discovery queries, and reverse-engineering blueprints."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ArtStyleSpec:
    """Definition of an AI video art style used for both classification and RE skills."""

    slug: str
    label: str
    short_description: str
    keywords: tuple[str, ...]
    strong_keywords: tuple[str, ...]
    search_queries: tuple[str, ...]
    rpm_multiplier: float  # Relative YouTube RPM weight vs baseline
    visual_signature: tuple[str, ...]
    camera_and_motion: tuple[str, ...]
    lighting_and_color: tuple[str, ...]
    audio_and_pacing: tuple[str, ...]
    typical_toolchain: tuple[str, ...]
    prompt_skeleton: str
    common_artifacts_to_audit: tuple[str, ...]
    storyline_patterns: tuple[str, ...] = field(default_factory=tuple)


ART_STYLES: dict[str, ArtStyleSpec] = {
    "cinematic-photorealism": ArtStyleSpec(
        slug="cinematic-photorealism",
        label="Cinematic Photorealism",
        short_description="Live-action photorealistic AI films, concept movie trailers, and high-budget VFX shorts.",
        keywords=(
            "photorealistic", "hyper realistic", "hyperrealistic", "live action",
            "cinematic", "unreal engine", "imax", "35mm", "anamorphic",
            "realistic ai", "concept trailer", "ai movie trailer",
        ),
        strong_keywords=(
            "photorealistic ai", "hyper realistic ai", "live action ai",
            "ai movie trailer", "concept trailer",
        ),
        search_queries=(
            "AI short film cinematic",
            "AI movie concept trailer",
            "Sora AI short film",
            "Veo 3 AI short film",
            "Kling AI short film photorealistic",
            "Seedance AI short film",
        ),
        rpm_multiplier=1.15,
        visual_signature=(
            "Shallow depth-of-field (f/1.4–f/2.8 bokeh), subtle anamorphic lens flares, 2.39:1 cinemascope letterboxing",
            "Natural skin micro-texture, specular eye catchlights, filmic halation on highlights",
            "Consistent 24fps motion blur cadence with controlled camera shake",
        ),
        camera_and_motion=(
            "Slow dolly-in, orbital hero shots, crane establishing shots, low-angle power framing",
            "Shot duration 2.5–4.5s per cut to hide temporal drift on faces and hands",
            "Match cuts on motion vectors (turning head, vehicle pass, door opening)",
        ),
        lighting_and_color=(
            "Teal-and-orange or desaturated bleach-bypass film LUTs",
            "Motivated practical lighting (rim light, volumetric fog shafts, golden-hour backlight)",
            "Lifted blacks with fine 35mm film grain overlay applied in post",
        ),
        audio_and_pacing=(
            "Hans Zimmer-style sub-bass braams, risers, and whooshes timed to scene transitions",
            "Foley layering (footsteps, cloth rustle, wind ambience) to mask silent AI generations",
            "Deep dramatic voiceover or sparse dialogue with lip-sync pass",
        ),
        typical_toolchain=(
            "Keyframes: Midjourney v6.1 / Flux.1 Pro / Imagen 3",
            "Image-to-Video: Kling 1.6/2.0, Runway Gen-3/4, Google Veo 2/3, OpenAI Sora, Seedance",
            "Face/Lip-Sync: LivePortrait, HeyGen, Sync Labs, Kling Lip-Sync",
            "Post/Upscale: Topaz Video AI (4K + 24fps), DaVinci Resolve (LUT + halation + grain)",
        ),
        prompt_skeleton=(
            "[Shot Type + Lens e.g. 35mm anamorphic medium close-up], [Subject + wardrobe + expression], "
            "[Environment + atmospheric weather], [Lighting e.g. dramatic volumetric rim light], "
            "[Camera movement e.g. slow dolly-in], photorealistic cinema still, 24fps film grain, --ar 21:9"
        ),
        common_artifacts_to_audit=(
            "Finger/hand topology drift across frames",
            "Background crowd faces warping during camera pans",
            "Inconsistent costume/prop continuity between cuts",
            "Unnatural eye-blink cadence or micro-jitter in lip-sync",
        ),
        storyline_patterns=(
            "High-concept 'What If' trailer montage escalating in 3 acts",
            "Lone protagonist surviving an apocalyptic or sci-fi revelation",
            "Twist-ending 2–4 minute micro-thriller",
        ),
    ),
    "3d-pixar-disney": ArtStyleSpec(
        slug="3d-pixar-disney",
        label="3D Pixar / Disney Animation",
        short_description="Stylized 3D CGI animated stories, expressive animal/character shorts, and wholesome emotional tales.",
        keywords=(
            "pixar", "disney", "3d animation", "3d animated", "cute cat", "cat story",
            "ai cat", "kitten", "puppy", "dog story", "cartoon 3d", "animated short",
            "wholesome", "heartwarming", "baby", "cute animal", "talking animal",
            "cgi", "blender", "3d cartoon",
        ),
        strong_keywords=(
            "ai cat story", "pixar style ai", "disney pixar ai", "3d animated ai short",
            "cute ai cat", "ai animal story", "pixar ai",
        ),
        search_queries=(
            "AI cat story 3D animation",
            "Pixar style AI short film",
            "AI 3D animated emotional story",
            "Disney Pixar AI video",
        ),
        rpm_multiplier=0.85,
        visual_signature=(
            "Exaggerated expressive eyes (large iris, dual specular catchlights), soft subsurface scattering on skin/fur",
            "Rounded silhouettes, clean PBR materials, groomed strand-level fur/feathers",
            "Vibrant, high-saturation storybook color palettes with warm key lighting",
        ),
        camera_and_motion=(
            "Eye-level character tracking shots, gentle push-ins on emotional facial reactions",
            "Fast 1.5–3s cut cadence for Shorts; expressive squash-and-stretch micro-movements",
            "Clear figure-ground separation so characters pop on mobile vertical screens",
        ),
        lighting_and_color=(
            "Warm golden key light paired with soft sky-blue fill and crisp rim light",
            "High contrast between sad/rainy blue Act 2 and warm glowing Act 3 resolution",
            "Clean, noise-free renders with gentle bloom on magic or sunlight",
        ),
        audio_and_pacing=(
            "Emotional piano/strings swells (or viral meow/sad-violin meme tracks for cat Shorts)",
            "Crisp cartoon foley (tiny footsteps, purrs, door creaks, sighs)",
            "Zero-dialogue visual storytelling (globally accessible across languages!)",
        ),
        typical_toolchain=(
            "Character Sheets & Keyframes: Midjourney (--cref / --sref) or Flux LoRA for character consistency",
            "Animation: Kling AI / Hailuo MiniMax / Runway Gen-3 / Luma Dream Machine",
            "Audio: ElevenLabs SFX + Suno / Udio emotional instrumental score",
            "Editing: CapCut / Premiere Pro with speed ramps and subtle zoom keyframes",
        ),
        prompt_skeleton=(
            "3D Pixar Disney style CGI render, [cute expressive character with consistent outfit/markings], "
            "[clear emotional pose and action], [cozy or dramatic miniature environment], "
            "soft subsurface scattering, studio rim lighting, Octane/RenderMan quality, 8k, --ar 9:16"
        ),
        common_artifacts_to_audit=(
            "Character markings/clothing drifting between shots (broken character consistency)",
            "Extra paws/tails or morphing props during walk cycles",
            "Uncanny mouth movement when dialogue is attempted instead of silent acting",
        ),
        storyline_patterns=(
            "Underdog/abandoned animal overcomes hardship and finds love or success",
            "Silent emotional sacrifice -> twist reveal -> heartwarming reunion",
            "Comedic slice-of-life mishap with instant visual payoff in <45 seconds",
        ),
    ),
    "anime-ghibli": ArtStyleSpec(
        slug="anime-ghibli",
        label="Anime & Studio Ghibli",
        short_description="2D cel-shaded Japanese anime, painterly Ghibli worlds, shonen battles, and atmospheric anime shorts.",
        keywords=(
            "anime", "ghibli", "studio ghibli", "manga", "shonen", "makoto shinkai",
            "cel shaded", "2d anime", "ai anime", "samurai", "cyberpunk anime",
            "lofi anime", "japanese animation", "sakura", "waifu", "mecha",
        ),
        strong_keywords=(
            "ai anime", "studio ghibli ai", "ghibli style ai", "ai anime short",
            "ai anime trailer", "anime op ai", "ai manga animation",
        ),
        search_queries=(
            "AI anime short film",
            "Studio Ghibli style AI video",
            "AI generated anime fight scene",
            "AI anime trailer",
        ),
        rpm_multiplier=0.95,
        visual_signature=(
            "Crisp ink lineart with cel-shaded 2-tone/3-tone shadows OR hand-painted gouache backgrounds (Ghibli)",
            "Dramatic sky clouds, volumetric sunbeams, floating cherry blossoms/embers/dust motes",
            "Expressive anime eye highlights, speed lines, and impact frames in action beats",
        ),
        camera_and_motion=(
            "Limited-animation 12fps (animated on 2s) feel for authentic anime cadence",
            "Dynamic sakuga camera sweeps during combat; serene parallax pans for Ghibli landscapes",
            "Hold frames with fluttering hair/cloth/grass to convey mood without warping",
        ),
        lighting_and_color=(
            "Makoto Shinkai twilight magentas/cyans OR Miyazaki lush emerald greens and warm creams",
            "Strong bloom/glow pass on magic, blades, and sunlit cloud rims",
            "Subtle paper/cel texture and chromatic aberration on high-impact frames",
        ),
        audio_and_pacing=(
            "J-Rock / orchestral anime OP music OR nostalgic Joe Hisaishi-inspired piano & flute",
            "Japanese voiceover (ElevenLabs / Fish Audio) with stylized English subtitles",
            "Sharp sword-clash, wind-whoosh, and cicada/train-crossing ambient SFX",
        ),
        typical_toolchain=(
            "Keyframes: Niji 6 (Midjourney) / Pony/Illustrious SDXL / Flux Anime LoRAs",
            "Video: Kling AI (anime mode), Vidu, Hailuo, Runway, AnimateDiff/ComfyUI",
            "Post: Frame-rate decimation to 12fps/15fps + After Effects glow/shake/impact frames",
        ),
        prompt_skeleton=(
            "2D Japanese anime film still, [Studio Ghibli painterly / modern MAPPA sakuga] style, "
            "[character design + dynamic pose], [detailed hand-painted background], "
            "dramatic cel shading, volumetric sunlight, crisp linework, 1990s/modern anime aesthetic"
        ),
        common_artifacts_to_audit=(
            "Lineart boiling/swimming across consecutive frames",
            "2D anime suddenly morphing into 3D CGI texture mid-clip",
            "Inconsistent weapon geometry or asymmetric eyes during camera pans",
        ),
        storyline_patterns=(
            "Nostalgic slice-of-life journey through magical countryside",
            "High-stakes shonen duel or anime opening (OP) montage",
            "Reimagining classic Western movies/games as 1990s anime",
        ),
    ),
    "dark-fantasy-gothic": ArtStyleSpec(
        slug="dark-fantasy-gothic",
        label="Dark Fantasy & Gothic Lore",
        short_description="1970s/80s dark fantasy aesthetic, medieval gothic worlds, eldritch knights, and atmospheric lore videos.",
        keywords=(
            "dark fantasy", "gothic", "medieval", "eldritch", "elden ring", "berserk",
            "knight", "dungeon", "sorcerer", "wizard", "necromancer", "cursed",
            "1970s dark fantasy", "1980s dark fantasy", "fantasy lore", "dragon",
            "grimdark", "bloodborne", "soulsborne", "folklore",
        ),
        strong_keywords=(
            "dark fantasy ai", "1970s dark fantasy", "1980s dark fantasy", "ai dark fantasy",
            "gothic fantasy ai", "eldritch ai",
        ),
        search_queries=(
            "AI dark fantasy video",
            "1970s dark fantasy AI",
            "1980s dark fantasy AI movie",
            "AI gothic medieval lore",
        ),
        rpm_multiplier=1.10,
        visual_signature=(
            "Heavy 1970s/80s Panavision optical grain, soft vintage lens bloom, muted moss/sepia/crimson palette",
            "Monumental gothic architecture, tattered cloaks, weathered armor, mist-shrouded swamps",
            "Frank Frazetta / Zdzislaw Beksinski / Pan's Labyrinth painterly chiaroscuro",
        ),
        camera_and_motion=(
            "Hypnotic slow push-ins and drifting atmospheric pans (often 3–6s per shot)",
            "Minimal frantic motion—subtle cape billow, flickering torchlight, drifting ash/fog",
            "Cross-dissolves and dip-to-black transitions that feel like cursed archival reels",
        ),
        lighting_and_color=(
            "Low-key chiaroscuro lighting with deep crushed shadows and amber torch highlights",
            "Desaturated greens, bone whites, oxidized gold, and blood reds",
            "Heavy analog film halation, vignette, and occasional 16mm/35mm dust scratches",
        ),
        audio_and_pacing=(
            "Dungeon synth, dark ambient drones, slowed choral chants, or melancholic lute",
            "Deep gravelly narrator voice delivering mythic/cryptic lore",
            "Distant thunder, howling wind, clanking armor, crackling hearth fire",
        ),
        typical_toolchain=(
            "Keyframes: Midjourney v6 (--sref vintage fantasy stills) / Flux Dark Fantasy LoRA",
            "Video: Kling / Runway Gen-3 / Luma with low motion-scale (0.2–0.4) to preserve painterly texture",
            "Music: Suno / Udio ('1980s dungeon synth dark ambient tape saturation')",
            "Post: DaVinci Resolve / Premiere with 16mm grain overlay + VHS/CRT softening",
        ),
        prompt_skeleton=(
            "1978 dark fantasy film still shot on 35mm Panavision, [knight/sorcerer/eldritch creature], "
            "[misty gothic cathedral or cursed forest], chiaroscuro torchlight, muted earthy palette, "
            "heavy film grain, soft vintage halation, eerie mythic atmosphere"
        ),
        common_artifacts_to_audit=(
            "Over-sharpened modern digital look breaking the 1970s/80s analog illusion",
            "Armor plates or sword hilts melting during camera movement",
            "Excessive motion speed ruining the hypnotic ambient pacing",
        ),
        storyline_patterns=(
            "World-building lore compendium ('Forbidden Realms', 'Lost Orders of Knights')",
            "Slow-burn gothic pilgrimage toward an ancient boss or curse",
            "Retro-styled 'lost 1982 fantasy movie' trailer or scene compilation",
        ),
    ),
    "retro-80s-vhs-synthwave": ArtStyleSpec(
        slug="retro-80s-vhs-synthwave",
        label="Retro 80s / VHS / Synthwave",
        short_description="1980s/90s VHS commercials, retro Panavision parodies, analog sitcoms, and neon synthwave edits.",
        keywords=(
            "80s", "1980s", "90s", "1990s", "vhs", "retro", "synthwave", "vaporwave",
            "panavision", "commercial", "sitcom", "nostalgia", "crt", "analog",
            "retro futuristic", "cassette", "arcade", "super panavision", "50s",
        ),
        strong_keywords=(
            "1950s super panavision", "super panavision 70", "80s ai trailer",
            "1980s ai", "ai vhs", "retro ai commercial", "80s dark fantasy",
        ),
        search_queries=(
            "1950s Super Panavision 70 AI",
            "1980s AI movie trailer",
            "AI retro VHS commercial",
            "80s sitcom AI video",
        ),
        rpm_multiplier=1.15,
        visual_signature=(
            "4:3 aspect ratio (for VHS/TV) or 2.20:1 (for Super Panavision 70), scanlines, chroma bleed",
            "Period-accurate hair, wardrobe, CRT monitors, wood-panel interiors, practical puppet/matte effects",
            "Warm Technicolor saturation (50s/60s) OR neon magenta/cyan haze (80s)",
        ),
        camera_and_motion=(
            "Static tripod sitcom framing, cheesy zoom-ins, whip-pans, and cheesy freeze-frame intros",
            "Deliberate slight tracking wobble and VHS tape jitter",
            "Quick commercial montage cuts (1.5–2.5s) synced to upbeat synth beats",
        ),
        lighting_and_color=(
            "Harsh studio tungsten lighting for 80s TV/commercials; Technicolor three-strip for 50s trailers",
            "Chromatic aberration (RGB channel split), bloom on highlights, lowered sharpness",
            "Timestamp OSD overlays ('PLAY ►', 'REC ●', '1987-08-14') when mimicking home video",
        ),
        audio_and_pacing=(
            "Transatlantic 1950s announcer or cheesy 1980s infomercial voiceover with band-pass EQ (300Hz–3kHz)",
            "Analog synthwave, slap-bass sitcom jingles, or vintage orchestral brass",
            "Tape hiss, vinyl crackle, and VCR mechanical click transitions",
        ),
        typical_toolchain=(
            "Keyframes: Midjourney v6 ('1950s Super Panavision 70' / '1984 VHS screenshot')",
            "Video: Runway Gen-3 / Kling / Hailuo / Sora",
            "Audio: ElevenLabs (vintage narrator) + EQ/tape-saturation filter + Suno retro track",
            "Post: NTSC-RS / After Effects VHS plugin for authentic analog signal degradation",
        ),
        prompt_skeleton=(
            "[1950s Super Panavision 70 film still / 1986 VHS commercial frame], [reimagined modern pop-culture subject], "
            "period-accurate practical costumes and set design, [Technicolor / studio tungsten] lighting, "
            "authentic optical grain, slight lens softness, vintage color science"
        ),
        common_artifacts_to_audit=(
            "Modern smartphones, LED fonts, or contemporary haircuts leaking into period scenes",
            "Fake digital VHS overlays that look too clean instead of true chroma subsampling",
            "Garbled vintage product text/logos on commercial packaging",
        ),
        storyline_patterns=(
            "Modern franchise reimagined as a 1950s Panavision or 1980s sitcom trailer",
            "Absurdist retro infomercial / cursed 80s instructional video",
            "Nostalgic era-encapsulation montage with ironic humor",
        ),
    ),
    "claymation-stop-motion": ArtStyleSpec(
        slug="claymation-stop-motion",
        label="Claymation & Stop-Motion",
        short_description="Tactile plasticine claymation, felt/wool stop-motion, Lego/miniature dioramas, and handcrafted AI animation.",
        keywords=(
            "claymation", "stop motion", "stop-motion", "clay", "plasticine",
            "felt", "plush", "wool", "knitted", "miniature", "diorama", "lego",
            "aardman", "tim burton", "coraline", "puppet", "handmade", "tilt shift",
        ),
        strong_keywords=(
            "ai claymation", "claymation ai", "stop motion ai", "ai stop motion",
            "ai lego", "ai miniature", "wool felt ai",
        ),
        search_queries=(
            "AI claymation short film",
            "AI stop motion animation",
            "AI miniature world diorama video",
            "AI felt puppet animation",
        ),
        rpm_multiplier=1.00,
        visual_signature=(
            "Visible thumbprints on clay, stray wool fibers on felt, miniature set glue/wood grain",
            "Macro tilt-shift shallow depth of field making everything feel 6 inches tall",
            "Slightly imperfect hand-sculpted proportions with charming tactile flaws",
        ),
        camera_and_motion=(
            "Choppy 8–12fps stepped stop-motion frame rate (CRITICAL: never smooth 60fps!)",
            "Locked-off miniature tabletop camera or tiny incremental push-ins",
            "Micro-jitter between frames simulating physical puppet manipulation",
        ),
        lighting_and_color=(
            "Warm tabletop practical lamps, miniature spotlights, softbox studio reflections on glossy clay",
            "Cozy earthy tones (Wes Anderson / Aardman) OR moody Coraline blues/purples",
            "Subtle vignette and real-world miniature shadow falloff",
        ),
        audio_and_pacing=(
            "Quirky pizzicato strings, accordion, marimba, or playful whistled melodies",
            "Tactile ASMR-like foley (squishing clay, tiny clicks, paper rustling, wooden taps)",
            "Whimsical deadpan narration or expressive gibberish/grunts",
        ),
        typical_toolchain=(
            "Keyframes: Midjourney / Flux with claymation/stop-motion/tilt-shift descriptors",
            "Video: Kling / Runway / Hailuo -> POST-PROCESS frame rate down to 10–12fps (Posterize Time)",
            "Post: Premiere/After Effects Posterize Time (10fps) + slight luminance flicker",
        ),
        prompt_skeleton=(
            "Handcrafted stop-motion claymation frame, [sculpted plasticine/felt character with visible thumbprints], "
            "[miniature cardboard and wood diorama set], macro tilt-shift lens, warm studio tabletop lighting, "
            "Aardman/Laika tactile craft aesthetic, shallow depth of field"
        ),
        common_artifacts_to_audit=(
            "Smooth 30/60fps interpolation destroying the stop-motion illusion",
            "Clay surfaces suddenly turning smooth/glossy like standard 3D CGI",
            "Miniature scale breaking due to wrong depth-of-field or flat lighting",
        ),
        storyline_patterns=(
            "Tiny handcrafted world/cooking/crafting loop with satisfying ASMR foley",
            "Quirky dark-comedy fable in a miniature town",
            "Pop-culture movie scenes recreated in tactile claymation or Lego",
        ),
    ),
    "cyberpunk-sci-fi": ArtStyleSpec(
        slug="cyberpunk-sci-fi",
        label="Cyberpunk & Sci-Fi Futurism",
        short_description="Neon megacities, space operas, robotic futures, AI dystopias, and futuristic world-building shorts.",
        keywords=(
            "cyberpunk", "sci-fi", "scifi", "science fiction", "futuristic", "neon",
            "robot", "android", "cyborg", "space", "mars", "spaceship", "dystopia",
            "blade runner", "megacity", "2077", "2050", "2100", "future", "alien",
            "mech", "humanoid", "singularity",
        ),
        strong_keywords=(
            "cyberpunk ai", "sci-fi ai short", "ai sci fi", "ai futuristic",
            "ai robot short film", "ai space movie", "ai dystopia",
        ),
        search_queries=(
            "AI sci-fi short film",
            "AI cyberpunk movie",
            "AI futuristic world 2100",
            "AI robot short film",
        ),
        rpm_multiplier=1.25,
        visual_signature=(
            "Rain-slicked asphalt neon reflections, holographic signage, massive brutalist megastructures",
            "Intricate mechanical greebles on androids, exosuits, and spacecraft hulls",
            "Atmospheric haze, volumetric searchlights, floating vehicles/drones",
        ),
        camera_and_motion=(
            "Sweeping aerial drone establishes through vertical city canyons",
            "Slow-motion tracking shots through neon rain; HUD/UI screen inserts",
            "Scale-emphasizing wide shots contrasting a tiny human against colossal architecture",
        ),
        lighting_and_color=(
            "High-contrast cyan/electric-blue vs hot-magenta/amber neon split toning",
            "Wet specular reflections, bioluminescent accents, stark clinical white for lab scenes",
            "Anamorphic horizontal blue lens flares",
        ),
        audio_and_pacing=(
            "Vangelis/Blade Runner analog brass pads, pulsing cyberpunk basslines, glitch percussions",
            "Futuristic UI beeps, servo whirs, rain hiss, distant siren/hovercraft hum",
            "Philosophical narration about humanity, consciousness, or the singularity",
        ),
        typical_toolchain=(
            "Keyframes: Midjourney v6.1 / Flux.1 Dev+Pro (architectural & sci-fi precision)",
            "Video: Sora / Veo / Kling / Runway Gen-3 Alpha Turbo",
            "Audio: Suno/Udio cyberpunk score + ElevenLabs + sci-fi SFX pack",
            "Post: DaVinci Resolve halation + optical flare + subtle glitch transitions",
        ),
        prompt_skeleton=(
            "Cinematic cyberpunk sci-fi film still, [android/explorer in futuristic techwear], "
            "[colossal rain-soaked neon megacity or orbital station], volumetric holographic fog, "
            "cyan and amber neon reflections, anamorphic lens flare, Blade Runner 2049 cinematography"
        ),
        common_artifacts_to_audit=(
            "Nonsensical garbled text on neon signs and HUD displays",
            "Inconsistent vehicle trajectories or gravity-defying background traffic",
            "Mechanical limbs fusing together during walk cycles",
        ),
        storyline_patterns=(
            "Speculative future timeline ('Humanity in 2050, 2100, 3000')",
            "Android discovering emotion or rebelling against a megacorporation",
            "Deep-space exploration / first-contact cosmic revelation",
        ),
    ),
    "surreal-horror-liminal": ArtStyleSpec(
        slug="surreal-horror-liminal",
        label="Surreal Horror & Liminal Spaces",
        short_description="Uncanny valley horror, analog horror, backrooms/liminal spaces, megalophobia, and eerie dreamcore.",
        keywords=(
            "horror", "scary", "creepy", "liminal", "backrooms", "uncanny",
            "analog horror", "nightmare", "surreal", "thalassophobia", "megalophobia",
            "found footage", "weirdcore", "dreamcore", "haunted", "ghost", "monster",
            "lovecraft", "disturbing", "scp", "phobia", "eerie",
        ),
        strong_keywords=(
            "ai horror", "ai scary", "analog horror ai", "ai backrooms",
            "ai liminal", "ai megalophobia", "ai thalassophobia", "ai nightmare",
        ),
        search_queries=(
            "AI horror short film",
            "AI scary video",
            "AI backrooms liminal space",
            "AI thalassophobia megalophobia",
            "AI analog horror",
        ),
        rpm_multiplier=1.05,
        visual_signature=(
            "Uncanny symmetry, endless empty fluorescent corridors, colossal submerged or fog-shrouded entities",
            "Found-footage camcorder grain, bodycam/dashcam fisheye distortion, night-vision green",
            "Intentionally leveraging AI's eerie morphing/dream-logic as a feature rather than a bug",
        ),
        camera_and_motion=(
            "First-person handheld POV walking down hallways or diving underwater",
            "Unsettling slow zoom-ins on a figure standing too still in the distance",
            "Sudden hard cuts, brief static glitches, or jarring perspective shifts",
        ),
        lighting_and_color=(
            "Sickly fluorescent yellow-green, pitch-black flashlights, murky deep-ocean teal",
            "Crushed shadows leaving 60%+ of frame in darkness to trigger imagination",
            "Harsh direct flash photography look (liminal / 2000s digicam aesthetic)",
        ),
        audio_and_pacing=(
            "Sub-bass infrasound hums, fluorescent buzz, distant echoing footsteps, distorted music boxes",
            "Long tense silences broken by sudden metallic groans or whispered distortion",
            "Minimal or clinical EAS (Emergency Alert System) / TTS narration",
        ),
        typical_toolchain=(
            "Keyframes: Midjourney (--weird / --chaos parameters) / Flux",
            "Video: Runway Gen-3 / Kling / Luma (morphing between keyframes for nightmare transitions)",
            "Audio: Freesound/ElevenLabs SFX + pitched-down reverb ambience",
            "Post: Camcorder/bodycam OSD overlay, chromatic aberration, tape glitch cuts",
        ),
        prompt_skeleton=(
            "Found footage 2004 camcorder frame, [eerie liminal space or colossal shadowed entity], "
            "harsh direct flashlight beam cutting through thick fog, sickly fluorescent cast, "
            "uncanny unsettling atmosphere, low-res VHS compression artifacts, first-person POV"
        ),
        common_artifacts_to_audit=(
            "Accidental comedy when monster anatomy looks silly rather than obscured in shadow",
            "Over-lit frames killing suspense (horror relies on negative space)",
            "Clean modern UI/fonts breaking found-footage immersion",
        ),
        storyline_patterns=(
            "Escalating phobia countdown ('Deepest Ocean Creatures', 'Scariest Places on Earth')",
            "Found-footage expedition that encounters an inexplicable entity",
            "Rules-based survival horror ('If you hear knocking at 3 AM, do not look up')",
        ),
    ),
    "historical-epic-documentary": ArtStyleSpec(
        slug="historical-epic-documentary",
        label="Historical Epic & Documentary POV",
        short_description="Hyper-real ancient history reconstructions, 'A Day in the Life' POVs, mythology, and educational epics.",
        keywords=(
            "history", "historical", "ancient", "rome", "roman", "egypt", "pharaoh",
            "viking", "spartan", "greek", "medieval", "biblical", "bible", "jesus",
            "pov you wake up", "day in the life", "civilization", "empire", "dynasty",
            "documentary", "ww2", "samurai", "gladiator", "pyramid", "mythology",
            "evolution", "prehistoric", "dinosaur",
        ),
        strong_keywords=(
            "ai history", "ancient rome ai", "ancient egypt ai", "pov you wake up in",
            "a day in the life ai", "biblical ai", "historical ai", "ai documentary",
        ),
        search_queries=(
            "POV you wake up in ancient Rome AI",
            "AI historical documentary ancient",
            "AI biblical story cinematic",
            "AI ancient Egypt realistic",
            "A day in the life ancient AI",
        ),
        rpm_multiplier=1.35,  # Educational / history documentaries command high YouTube RPM!
        visual_signature=(
            "Grounded naturalistic textures: dusty stone, sweat, woven linen, weathered bronze, mud streets",
            "Bustling crowds and architecturally researched landmarks (Colosseum, Giza, Tenochtitlan)",
            "Documentary handheld realism OR sweeping National Geographic / Ridley Scott epic framing",
        ),
        camera_and_motion=(
            "First-person GoPro/POV waking up and walking through an ancient city (viral 2025–2026 format!)",
            "Sweeping aerial reveals of reconstructed wonders + intimate close-ups of craftsmen/soldiers",
            "Measured 3–5s documentary shot pacing allowing viewers to absorb historical detail",
        ),
        lighting_and_color=(
            "Naturalistic Mediterranean sunlight, dusty golden-hour haze, oil-lamp interiors",
            "Earthy ochre, terracotta, sand, bronze, and deep indigo skies",
            "Subtle documentary color grade without overly artificial neon/HDR bloom",
        ),
        audio_and_pacing=(
            "Authoritative British/cinematic documentary narrator (ElevenLabs)",
            "Rich historical soundscape: bustling market chatter, chariot wheels, blacksmith hammers, sea waves",
            "Evocative regional instrumentation (duduk, oud, war drums, strings)",
        ),
        typical_toolchain=(
            "Research & Script: Historical accuracy pass + beat-by-beat visual shot list",
            "Keyframes: Midjourney v6.1 / Flux.1 Pro (period-accurate costume & architecture prompts)",
            "Video: Kling / Veo / Sora / Runway (first-person POV motion prompts)",
            "Voice & Sound: ElevenLabs documentary voice + layered ambient crowd/nature stems",
        ),
        prompt_skeleton=(
            "First-person POV documentary film still, [walking through bustling Ancient Rome market in 110 AD], "
            "historically accurate wool tunics and sandstone stalls, dusty golden Mediterranean sunlight, "
            "naturalistic skin and fabric textures, 35mm documentary realism, candid unposed crowd"
        ),
        common_artifacts_to_audit=(
            "Anachronisms (modern glasses, wristwatches, paved asphalt, electric streetlights)",
            "Hollywood fantasy armor instead of historically plausible garments",
            "Repetitive clone faces in bustling market crowds",
        ),
        storyline_patterns=(
            "Immersive 2nd-person POV ('POV: You wake up as a Roman citizen in 79 AD')",
            "Rise-and-fall documentary of an empire, battle, or mythological figure",
            "Visually narrated biblical or ancient mythological epic",
        ),
    ),
    "2d-illustrated-storybook": ArtStyleSpec(
        slug="2d-illustrated-storybook",
        label="2D Illustrated & Storybook Motion",
        short_description="Oil-painted, watercolor, comic-book, ukiyo-e, or illustrated motion-comic visual storytelling.",
        keywords=(
            "watercolor", "oil painting", "illustration", "illustrated", "storybook",
            "comic", "graphic novel", "motion comic", "2d animation", "hand drawn",
            "sketch", "ink", "painting", "art style", "ukiyo-e", "fable", "fairy tale",
            "bedtime story", "animated story", "philosophical", "stoic", "zen",
        ),
        strong_keywords=(
            "ai storybook", "ai motion comic", "oil painting ai", "watercolor ai",
            "illustrated ai story", "ai fairy tale", "ai comic",
        ),
        search_queries=(
            "AI illustrated story animation",
            "AI storybook video",
            "AI motion comic",
            "AI watercolor animation short",
        ),
        rpm_multiplier=1.10,
        visual_signature=(
            "Visible brushwork, cold-press watercolor paper grain, ink cross-hatching, or gold-leaf accents",
            "Cohesive illustration style locked via style reference (--sref) across every scene",
            "Clean compositional negative space for captions, quotes, or storybook typography",
        ),
        camera_and_motion=(
            "Gentle 2.5D parallax/Ken Burns camera drift combined with subtle localized AI motion (water, clouds, eyes)",
            "Page-turn or ink-bleed transitions between narrative beats",
            "Calm 4–7s scene holds suited for reflective narration",
        ),
        lighting_and_color=(
            "Harmonious limited color palettes (2–3 dominant hues per chapter)",
            "Painterly luminous highlights and soft warm paper undertones",
            "Consistent contrast curve so consecutive illustrations feel drawn by one artist",
        ),
        audio_and_pacing=(
            "Warm storytelling voiceover (calm, measured cadence with deliberate pauses)",
            "Acoustic guitar, solo cello, harp, or gentle rain/fireplace ambience",
            "Soft page-turn, quill-scratch, or wind-chime beat transitions",
        ),
        typical_toolchain=(
            "Keyframes: Midjourney (--sref style lock) / Flux Style LoRA / Leonardo AI",
            "Video: Kling / Runway / Hailuo with low motion intensity OR CapCut/AE 2.5D depth parallax",
            "Voice & Music: ElevenLabs warm narrator + Suno acoustic/ambient score",
        ),
        prompt_skeleton=(
            "Hand-painted [watercolor and ink / oil-on-canvas] storybook illustration, [subject and symbolic scene], "
            "visible textured brushwork on cold-press paper, warm harmonious limited palette, "
            "luminous painterly lighting, classic picture-book composition, consistent style"
        ),
        common_artifacts_to_audit=(
            "Style drift between scenes (e.g., watercolor turning into glossy 3D render)",
            "Textured paper grain stretching unnaturally during AI camera movement",
            "Over-animated limbs breaking the delicate illustrated aesthetic",
        ),
        storyline_patterns=(
            "Philosophical / stoic / Zen parable with a closing life lesson",
            "Folklore fairy tale or original bedtime storybook narrative",
            "Serialized comic-book / graphic-novel chapters",
        ),
    ),
}

# General high-yield discovery queries that pull viral 500k+ AI videos across all styles
GENERAL_AI_DISCOVERY_QUERIES: tuple[str, ...] = (
    "AI generated short film",
    "AI generated video viral",
    "Sora AI video",
    "Veo 3 AI video",
    "Kling AI video",
    "Runway Gen 3 short film",
    "AI animation short film",
    "Made with AI short film",
)

# Known AI video / image generation tools for automatic toolchain detection
AI_TOOL_PATTERNS: dict[str, tuple[str, ...]] = {
    "OpenAI Sora": ("sora", "sora 2", "openai sora"),
    "Google Veo": ("veo 2", "veo 3", "veo2", "veo3", "google veo"),
    "Kling AI": ("kling", "kling ai", "kling 1.6", "kling 2"),
    "Runway Gen-3/4": ("runway", "runwayml", "gen-3", "gen 3", "gen-4", "gen 4"),
    "Midjourney": ("midjourney", "mj v6", "niji"),
    "Hailuo / MiniMax": ("hailuo", "minimax"),
    "Luma Dream Machine": ("luma", "dream machine"),
    "Seedance": ("seedance",),
    "Pika": ("pika labs", "pika art", "pika 2"),
    "Flux": ("flux.1", "flux pro", "flux dev", "black forest labs"),
    "ElevenLabs": ("elevenlabs", "eleven labs"),
    "Suno / Udio": ("suno", "udio"),
    "ComfyUI / Stable Diffusion": ("comfyui", "stable diffusion", "sdxl", "animatediff"),
    "HeyGen / LivePortrait": ("heygen", "liveportrait", "sync labs"),
    "Wan / Vidu": ("wan 2.1", "wan2.1", "vidu"),
}
