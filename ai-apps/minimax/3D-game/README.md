# Puffy Brawl

A 3D arena brawler for the browser. Pick one of 25 puffy animal toys, built from a 5×5 character artwork, and fight the other 24 in 8 rounds of 3 opponents each.

## Play

Open `dist/index.html` in a browser. It is one self-contained file (about 2.4 MB): no install, no server, works offline.

## Controls

| Action | Keyboard / mouse | Gamepad |
|---|---|---|
| Move | WASD or arrow keys | Left stick or d-pad |
| Attack (tap for a combo) | J, Z or left click | A |
| Special | K, X or right click | X |
| Dash | L, C, Shift or Space | B or RB |
| Ultimate (when the fury bar is full) | E, Q, F, I or V | Y or RT |
| Pause / mute | P or Esc / M | Start |

Touch screens get a virtual stick and buttons. Menus work with Enter, the arrow keys, a click or a tap.

## How a run works

- **Rounds**: 8 rounds of 3 opponents, ordered from weakest to strongest. The last opponent of round 8 is the boss: it wears a crown and enrages when it is the only one left.
- **Between rounds**: pick 1 of 3 power-ups and recover 35% of your max health.
- **Losing**: you can retry the round with the health you started it with (at least 60% of max).
- **Winning**: knock out all 24 opponents to become champion.

## Roster

| # | Name | Species | Special | Type |
|---|---|---|---|---|
| 1 | Ellie | Elephant | Stomp Shockwave | Ground slam |
| 2 | Drake | Dragon | Fire Breath | Projectile |
| 3 | Cotton | Bunny | Bunny Blitz | Charge |
| 4 | Pebble | Dino | Rock Toss | Bomb toss |
| 5 | Miso | Cat | Splash Claws | Fan shot |
| 6 | Mochi | Cat | Tail Tornado | Whirlwind |
| 7 | Snow | Fluffy Cat | Snowball | Projectile |
| 8 | Hoot | Owl | Feather Fan | Fan shot |
| 9 | Bruno | Bear | Bear Rush | Charge |
| 10 | Koda | Husky | Frost Dash | Charge |
| 11 | Pip | Chick | Egg Bomb | Bomb toss |
| 12 | Lumi | Unicorn | Rainbow Mend | Heal |
| 13 | Honey | Bear | Honey Quake | Ground slam |
| 14 | Bubbles | Monster | Bubble Burst | Bomb toss |
| 15 | Prickles | Hedgehog | Spike Roll | Whirlwind |
| 16 | Rusty | Fox | Ember Leaves | Fan shot |
| 17 | Smokey | Cat | Shadow Puff | Projectile |
| 18 | Rosie | Dino | Tail Whip Dash | Charge |
| 19 | Woolly | Sheep | Wool Poof | Ground slam |
| 20 | Tofu | Cat | Tofu Toss | Bomb toss |
| 21 | Sunny | Chick | Peck Twister | Whirlwind |
| 22 | Teddy | Bear | Teddy Tremor | Ground slam |
| 23 | Moss | Dino | Leaf Dart | Projectile |
| 24 | Dotty | Dalmatian | Spot Spots | Fan shot |
| 25 | Splash | Dino | Aqua Jet | Projectile |

Stats (health, speed, attack, size) are in `src/roster.js`.

## Project layout

```
game/
  dist/index.html      the game, built output
  src/                 source code
    main.js            entry point
    game.js            game loop, states, rounds, camera, quality scaling
    fighter.js         fighter state machine, attacks, specials, animation
    ai.js              opponent AI
    puffy.js           builds the 3D character models
    roster.js          the 25 fighters and their stats
    upgrades.js        the 10 between-round power-ups
    arena.js           arena, sky, lighting, round themes
    fx.js              particles, rings, trails
    audio.js           procedural sound effects and music (WebAudio)
    input.js           keyboard, mouse, touch, gamepad
    ui.js              menus, HUD, character select
    bot.js             auto-play bot used for testing
    index.html, style.css
  assets/characters/   generated textures, height maps, meta.json
  build.mjs            bundles everything into dist/index.html
```

The asset pipeline and test scripts live outside this folder in `/workspace/build_tmp`.

## How the 3D characters are made

Each character has three generated assets in `assets/characters/`:

- `<id>_front.webp`: the original artwork, cut out.
- `<id>_back.webp`: the same artwork with the face painted out.
- `<id>_h.bin`: a 128×128 height map, the distance from each pixel to the character's outline.

`src/puffy.js` inflates the height map into a rounded front shell and back shell, then adds a thin rim wall along the outline so the two shells join into a closed toy.

## Rebuild

```bash
cd /workspace/game
npm install        # only if node_modules is missing
node build.mjs     # writes dist/index.html
```

To regenerate the character assets (about 15 seconds, needs Python with numpy, scipy, opencv and Pillow):

```bash
cd /workspace/build_tmp
python3 prep.py    # reads raw/ crops and ml/ cut-outs, writes game/assets/characters/
```

## URL options

- `?q=0`, `?q=1`, `?q=2`: force the quality level (0 = lower resolution, no shadows; 2 = full). Without it the game starts at full quality and steps down by itself if the frame rate is low.
- `?auto=1&speed=8`: a bot plays the game at the given speed (1 to 12).

## Tests

The scripts are in `/workspace/build_tmp` and drive the built game in headless Chromium:

```bash
python3 t_logic.py ui                 # menu flow: title, select, pause, upgrade, defeat, retry, victory
python3 t_logic.py auto 0,3,12,5      # full bot runs for the given roster indexes
python3 t_canvas.py                   # fight screenshots
python3 t_select.py                   # character select screenshots
```

## Tuning

- Fighter stats: `src/roster.js`.
- Power-ups: `src/upgrades.js`.
- Difficulty per round: `startRound` in `src/game.js` (enemy health ×(0.8 + 0.13·round), damage ×(0.7 + 0.08·round), and how many enemies may attack at once).

## Known limits

- Tested only in headless software rendering; frame rate on real hardware was not measured.
- Sound and music were never listened to.
- Touch and gamepad input were not tried on real devices.
- Difficulty was tuned against the test bot, which has never won a full run.
