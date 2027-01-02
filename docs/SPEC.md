# HLS PRO: Hyper Life Simulator

A realistic, top-down life simulator set in El Capitan, a city by the coast. You start in an old trailer park and work your way up: get a job, buy a house, start a business.

**How to read this spec**

- Plain text is what the nine handwritten pages say, or show in a drawing.
- 💡 marks a suggestion that is **not** on the pages. Each one is used unless you change it.
- The original pages are in [`pages/`](https://github.com/dewansa/game2/tree/claude/project-thread-99ey9t/docs/pages). The number at the end of a heading, such as (p4), is the page it came from.
- Pages 8 and 9 came later, after the first art round. Where they differ from pages 1 to 7, the newer pages win.

**Contents**

1. [Points to check](#1-points-to-check)
2. [Platform](#2-platform)
3. [Build order](#3-build-order)
4. [Look and art](#4-look-and-art)
5. [Sound](#5-sound)
6. [Screens and game flow](#6-screens-and-game-flow)
7. [On-screen display](#7-on-screen-display)
8. [Controls](#8-controls)
9. [Camera](#9-camera)
10. [Physics and traffic](#10-physics-and-traffic)
11. [Time and weather](#11-time-and-weather)
12. [Vehicles](#12-vehicles)
13. [In-game phone](#13-in-game-phone)
14. [Homes, jobs and ownership](#14-homes-jobs-and-ownership)
15. [Map creator](#15-map-creator)
16. [Settings](#16-settings)
17. [Road rules and police](#17-road-rules-and-police)
18. [Safe places and saves](#18-safe-places-and-saves)
19. [Changes after playing](#19-changes-after-playing)
20. [Playtest list](#20-playtest-list)

---

## 1. Points to check

You only need to answer the ones you disagree with, by letter and number, for example "A3: use 5 minutes instead".

### A. Unclear or contradictory on the pages

| # | What the page says | What I will do |
|---|---|---|
| A1 | The big logo is drawn "HLC", with an arrow and "S". | The logo reads **HLS PRO**. |
| A2 | You can fall asleep from "2 min before **sunrise**". That would leave almost no night to skip. | I read it as **sunset**. You can sleep from 2 minutes before sunset starts until sunrise. |
| A3 | The list goes sunrise, day, night, sunset. | The day runs sunrise, day, **sunset, night**. |
| A4 | The camera should come back "mid-smoothly", but also be "less smooth" so it is not dizzying. | The camera returns quickly and stops firmly, with no slow floating. Details are in [Camera](#9-camera). |
| A5 | The selling price was written over. It looks like **60%** of new. | Items sell for 60% of the new price. |
| A6 | "Available only w/ job" sits under the phone's camera, but its arrow points to the bank. | **Loans** need a job. The camera is always available, because RideLift needs it before you have that job. |
| A7 | "Super rare" has arrows from the 80s and 70s supercars. A third arrow, from the 90s supercar, runs off to the side. | All three are super rare. |
| A8 | EZmove shows both `.com` and `.org`. | `www.ezmove.com`. |
| A10 | The hunger icon looks like a globe. | An apple icon. |
| A11 | Steam should show "when cold", but there is no cold weather in the list. | Nights, sunrises and rainy days are cold enough for steam. No snow. |
| A12 | Planes and helicopters are in the sound list, but not in the vehicle list. | They fly over as sound and a moving shadow. You can't fly them. |

### B. Not on the pages, needed to build it

| # | Question | What I will do |
|---|---|---|
| B1 | How do you play on a phone screen? | Touch controls, listed in [Controls](#8-controls). |
| B3 | How are realistic sprites made? | 3D models rendered from straight above. See [How the art is made](#how-the-art-is-made). |
| B4 | Can the art use free photo-scanned materials, such as real asphalt and grass? | Yes, on models made for this game. Realism is much harder without them. |
| B5 | How much money do you start with? The drawing shows $92,012. | $500. The drawing is treated as an example from later in the game. |
| B6 | What happens at zero health? | You wake up at the hospital with a bill. You keep everything you own. |
| B7 | What do hunger and energy do? | Both drain slowly. Food refills hunger and sleep refills energy. At zero hunger you lose health, and at zero energy you can't sprint. |
| B8 | What does a loan cost? | You repay the amount plus 10%, taken in parts from your job pay. |
| B9 | What does a fake 911 call cost? | $250. |
| B10 | What do you get 10% cashback on? | Everything you buy in shops and on the phone, but not homes or vehicles. |
| B11 | What counts as illegal, and what do police do? | See [Road rules and police](#17-road-rules-and-police). An officer must see it. There are no weapons. |
| B12 | How does owning a business work? | You buy the building, assign $ vehicles as its fleet, and earn money each game day. |
| B13 | Is it multiplayer? | No, one player. |
| B14 | How is progress saved? | Automatically, in the browser on that device. It does not move between devices in the first version. |

### C. From pages 8 and 9

| # | What the page says | What I will do |
|---|---|---|
| C1 | Land Rover becomes "Rover". Rover was itself a real car brand. | Keep **Rover**, as you wrote it. If you want every name to be made up, "Rovan" would fit. |
| C2 | "Orion" is black, and the screen is also "day-time ambient". Black can't be read on a night background. | Black by day, white at night. |
| C3 | The 10s **midsize** pickup is based on a Silverado, which is a full-size truck. | Full-size, like the Silverado. |
| C4 | The Ranger Raptor has "(19')" beside it. | The shape of a 2019 Ranger, with a year from the 2020s. |
| C5 | The 10s city bus has "???" and then "International". | It is a **National**, like the school bus. |
| C6 | No base is given for the ambulances and the fire truck. | The ambulances use the 90s and 20s vans, and the fire truck is a National. |
| C7 | No roof icon on "school houses". | I read it as schools **and** houses. Neither gets an icon. |

### Settled

| # | Answer from pages 8 and 9 |
|---|---|
| A9 | Homes the player can buy start as an empty floor plan. You add the inner walls and items. |
| A13 | Vehicles look more or less like the real cars, with swapped brand names and invented models. |
| B2 | You select any object and type a description, and it gets built from that. |

---

## 2. Platform

The game runs in a web browser, with phone support.

💡 It runs on computers, iPhones and Android phones from one link, with nothing to install. On phones it is played sideways. Safari on iPhone is listed as [not supporting a screen rotation lock](https://web-platform-dx.github.io/web-features-explorer/features/screen-orientation-lock/), so the game asks the player to turn the phone.

💡 It is drawn with WebGL, which works on older phones too. The newer WebGPU [now ships in the major browsers](https://web.dev/blog/webgpu-supported-major-browsers), but not on every Android phone, so the game won't depend on it.

## 3. Build order

*(p6)*

1. **Art check.** I show samples of everything, from couches to dirt textures to crates to billboards. You give feedback, and this continues until the art is ready. At the end I show the art for **every single sprite in the game** on separate slides, for example Homes, Commercial, Plants, Cars, Water, Textures, People.
2. **Map creator.** I don't make the map. I make the tool that you build it with.
3. **The game.** Built once your map is finished, with plenty of detail.

**Where this stands (December 30):** the first art round was called "super-realistic, and good", with a list of [changes](#changes-after-the-first-art-round). The map creator is being built now, alongside those changes.

## 4. Look and art

*(p1, p3, p6, p7, p8)*

This is the top demand in the spec: **maximally realistic graphics. It has to look literally like real life.**

- All art is original, super realistic, and based on the drawings.
- The game must **not** look like a drawing.
- The view is **strictly top-down**. A gas station is seen as its flat roof from above, never from the side or at an angle (p6).
- The exceptions are parts like the phone and item slots. Those are drawn graphics that follow the layouts on the pages.

### Page 1: right and wrong

[Page 1](https://github.com/dewansa/game2/blob/claude/project-thread-99ey9t/docs/pages/page-1-look.jpg)

These differences are read from the two drawings.

| Should look like | Shouldn't look like |
|---|---|
| Stats sit on a soft shadow that fades into the scene | Stats sit in hard-edged black boxes |
| Rounded bars, where the empty part is a paler shade | Slanted bars with jagged marks |
| Clean minimap with N, S, roads and a few markers | Minimap crowded with arrows and small markers |
| Ground with mixed colors, grass patches and tire tracks | Ground in flat bands with a hard edge |
| Trailer roof with stains and a roof vent | Plain striped roof |
| Fence with posts, plants, uneven stepping stones | A plain line for the fence, no plants, even stones |
| Person with natural arms, reaching for the crate | Person as a stiff block |
| Pickup with real proportions, a glass windshield and lit tail lights | Narrower pickup with bright blue glass |
| The hint sits on a soft shadow | The hint is bare text |

### Changes after the first art round

*(p8)*

[Page 8](https://github.com/dewansa/game2/blob/claude/project-thread-99ey9t/docs/pages/page-8-fixes-map-creator-orion.jpg)

1. **Vehicles.** They need more personality. Older cars should look old, and newer ones shinier and smoother. Headlights and taillights look bad next to everything else and need fixing. Names follow the [vehicle list](#12-vehicles).
2. **People.** One female haircut seems to give people a triangular forehead. The page has a small sketch of the hair seen from above. The way people hold a phone looks odd.
3. **Houses and interiors.** Homes the player can buy get a floor plan only. Add more "NPC" buildings without interiors. Interiors for commercial buildings are missing and should be added.
4. **Roof markings.** Text on a roof saying what the building is looks out of place. Use a simple, modern icon instead, and none on buildings that don't need one, such as schools and houses. Those buildings stay in the game.
5. **Bookshelf.** It looks as if it has fallen over and faces the sky. It should stand upright, seen from above.
6. **Road textures.** Patched roads are all right, but need more refinement.

### Required effects

Footprints in sand, wet footprints after stepping in water, cars that are cleaner after rain, realistic door closing, puddles in rain, grass that sways in the wind, steam from exhausts and chimneys when cold, and more like these.

💡 For rain to clean a car, cars must also get dirty, so driving on dirt and mud adds grime.

### What is realistic to expect

**Achievable:** a still screenshot that looks close to a photo taken from a drone. Real materials, correct shadows, reflections in puddles, and light that changes through the day.

**Not achievable in a browser:** a moving game that nobody could tell from real video. The hardest parts are people walking close to the camera and large crowds. The camera also starts very close to the player, where flaws show most.

**On a phone:** the same art, with fewer effects at once. 💡 Phones start on Low or Med, depending on their speed.

### How the art is made

💡 The method, used for the first art round:

1. Model each object in 3D in Blender, to real-world size.
2. Cover it with photo-scanned materials that are free for any use, from [Poly Haven](https://polyhaven.com/license) and [ambientCG](https://docs.ambientcg.com/license).
3. Render it from exactly above, so that every sprite has the same angle and scale.
4. Export extra layers for each sprite, so that the sun, headlights and rain change it live in the game.

This keeps hundreds of sprites consistent. AI image generation tends to vary in angle, scale and lighting from one picture to the next, so it is the backup.

## 5. Sound

*(p3)*

Sound is also **fully realistic**. Character dialogue is not needed.

- Rain on roofs, and a "ting" on metal surfaces
- Exhaust sounds that differ between cars
- Footsteps that match the surface
- Tires on the road
- Wind, waves, city sounds, planes and helicopters
- Sound direction in 2D: you hear where a sound comes from

**Do not generate sounds.** If one must be generated, it has to be extremely realistic. The example of what to avoid is driving on gravel that sounds like loud scraping, such as scraping paper.

💡 Use real recordings with licenses that allow use in a game, and list the source and license of each file in the repo. Engine sounds are recordings that shift with engine speed. If I can't find a good recording, I ask you before using a generated one.

## 6. Screens and game flow

*(p4)*

[Page 4](https://github.com/dewansa/game2/blob/claude/project-thread-99ey9t/docs/pages/page-4-screens-controls.jpg)

### Loading screen

Plays when the game starts.

1. "**Orion Games** presents…" (p8). The logo is a green circle with a dark green rounded rectangle inside. "Orion" is black and "Games" is purple. This replaces the LL Games screen on page 4.
2. The large **HLS PRO** logo with "Hyper Life Simulator". "PRO" is bigger and bolder than drawn.

Background and colors follow the time of day in the game. Sunset counts as night.

### Home screen

- On the left: the HLS PRO logo, then **Play**, **Settings**, **Quit**.
- Behind it: a pretty fast flyover of the map, with no cloud cover.
- 💡 A web page can't always close itself, so Quit saves and returns to the loading screen.

### First time playing

A letter is shown first:

> Welcome to HLS PRO,
>
> You're here, in El Capitan. It's a nice city by the coast, lots of opportunities, get a nice job, but an old trailer park isn't all too bad! So work your way up, get a house, make a business, and thrive in this world!
>
> – Orion Games

Then **Customize Character**: Skin Color, Hair, Clothes, Accessories and Gender on the left, the choices in the middle, and a preview at the bottom right. It is available at all times, not only at the start.

### Entering the game

1. Show the full map with clouds.
2. Zoom in fast, with wind, onto the player's location.
3. If the player is outside, go straight to the game. If inside, fade to black and fade in inside the building.

### Exploration clouds

On the map and in the entering preview, unexplored areas are covered by clouds. Everything that has been visible on the player's minimap becomes explored. Sunny weather does **not** remove these clouds.

💡 The letter on page 4 is signed "LL Games". It becomes Orion Games, to match page 8.

## 7. On-screen display

*(p1, p4)*

| Place | What is shown |
|---|---|
| Top left | Money, then bars for health (red, heart), hunger (green) and energy (blue, lightning) |
| Bottom left | Round minimap with N and S |
| Top right | "ESC to main menu" |
| Near the object | A hint with the key to press, such as "**X** Move crate" |
| Bottom right, in any motor vehicle | Round car display, with a gasoline bar above it |
| Right side, when open | The phone, next to the car display |

💡 The car display shows speed, turn signals and the handbrake.

## 8. Controls

*(p4)*

| Action | Keyboard | 💡 Phone |
|---|---|---|
| Move | WASD or arrows | Thumb stick, bottom left |
| Interact | X | Tap the hint, or a button at bottom right |
| Sprint | N | Push the stick to its edge |
| Phone | C | Phone button |
| Inventory | Z | Bag button |
| Main menu | ESC | Menu button, top right |
| Steer | WASD or arrows | Left and right buttons, bottom left |
| Gas and brake | WASD or arrows | Two pedals, bottom right |
| Turn signals | Q and E | Two arrow buttons above the steering buttons |
| Handbrake, **realistic** | Spacebar | Handbrake button above the pedals |

💡 On phones, the minimap moves to the top left under the bars, so that thumbs don't cover it.

**Inventory:** a grid of 5 by 2 slots, each with an image and a name. Arrows or WASD move, and Enter selects. 💡 On phones, tap a slot.

All keys can be changed in Settings.

## 9. Camera

*(p2)*

- Starts very close to the player and zooms out with speed.
- Running shakes the camera in step with the feet.
- Rough surfaces and drifting make it vibrate.
- It does **not** simply turn with the player:

| Turn | Camera |
|---|---|
| Very small correction | Stays in place |
| Mid-size turn | Turns with the player |
| Very sharp or wide turn | Stays in place, then comes back "mid-smoothly" after the turn |

- It should be less smooth, so that it isn't dizzying.
- Settings has an option that keeps the camera flat relative to the map.

💡 Starting values, to tune by playing: small is under 10°, sharp is over 100°, and the return takes about 0.4 seconds with a firm stop. With the flat option on, north is always up. Settings also gets a shake slider.

## 10. Physics and traffic

*(p3)*

- Realistic, but possibly loosened a bit. **No arcade car physics.**
- The main focus is on cars, both yours and those of NPCs (the computer-controlled people).
- NPC drivers don't all go at the same speed. They brake for you and avoid you.
- NPC drivers follow traffic laws. The full list is in [Road rules and police](#17-road-rules-and-police).

💡 Each vehicle has its own weight, power, grip and braking. Wet roads and dirt have less grip.

## 11. Time and weather

*(p3, p5)*

One full day takes 26 real minutes.

| Part | Real time |
|---|---|
| Sunrise | 2 min |
| Day | 15 min |
| Sunset | 2 min |
| Night | 7 min, can be skipped by sleeping |

You wake at a random moment during or after sunrise. For when you can fall asleep, see point A2. 💡 "After" means within the first 2 minutes of the day.

| Weather | Chance |
|---|---|
| Sunny | 30% |
| Partially sunny | 30% |
| Cloudy | 10% |
| Rain | 15% |
| Heavy rain / rain storm | 15% |

💡 The weather is picked again about every 6 real minutes, and changes gradually.

## 12. Vehicles

*(p5, p8, p9)*

[Page 5](https://github.com/dewansa/game2/blob/claude/project-thread-99ey9t/docs/pages/page-5-time-vehicles-map-creator.jpg)

[Page 9](https://github.com/dewansa/game2/blob/claude/project-thread-99ey9t/docs/pages/page-9-vehicle-bases-names.jpg)

**Marks:** 🚨 also a police version. 💵 also usable for businesses, for example as a fleet. 🚪 also a coupe version. A vehicle with both 🚨 and 💵 means you can work as a police officer.

Each vehicle looks more or less like a real car from its era. Its brand is swapped for the name on page 9, its label is a year from the decade instead of "2000s sedan", and it carries no real badges.

💡 The model names, years and boat names are invented, as page 9 asks. The same list, with the real-world base of each vehicle, is in [`vehicles.json`](vehicles.json), which the art and the map creator use too.

There are 53 vehicles and 6 trailers.

**Pickups** (4)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 80s creaky pickup, **the first car** | 1984 Relco R-150 |  |
| 2000s dually | 2006 Buffalo Stampede 3500 Diesel |  |
| 20s offroad compact | 2021 Relco Drifter Talon |  |
| 10s midsize | 2015 Solstice Ridgeback | 💵 |

**Super and GT cars** (6)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 20s hypercar | 2022 Exotica Zephyrine |  |
| 10s supercar | 2017 Fuloni 480 GT |  |
| 90s GT car | 1996 Astrom V7 Tourer |  |
| 90s supercar | 1993 Exotica EX110 | Super rare |
| 80s supercar | 1988 Fuloni T40 | Super rare |
| 70s supercar | 1978 Bulloni Cortante | Super rare |

**Muscle cars** (4)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 90s muscle car | 1995 Relco Palomino Sonic 1 |  |
| 70s muscle car | 1971 Solstice Cabrera |  |
| 2010s muscle car | 2015 Buffalo Contender |  |
| 60s pony car | 1967 Relco Palomino Fastback |  |

**Sedans** (8)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 90s | 1996 Relco Regent | 🚨💵 |
| 2000s | 2004 Crowna Cambria | 🚪💵 |
| 2010s | 2014 Solstice Zuma | 🚪🚨💵 |
| 50s old | 1956 Solstice Bel Mar |  |
| 70s old | 1975 Dominator El Rey |  |
| 80s compact | 1985 Buffalo Libra | 🚪 |
| 20s luxury | 2021 Elsor Apparition | 🚪 |
| 2020s sporty | 2021 Buffalo Hellhorn |  |

**SUVs** (5)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 2000s big 3-row | 2003 Sultan Admiral | 🚨💵 |
| 10s compact | 2013 Shinta Jinx | 🚨💵 |
| 20s luxury | 2022 Luxor Karnak |  |
| 90s big 3-row | 1997 Bombler Klondike |  |
| 70s luxury | 1976 Rover Highland |  |

**Vans and box trucks** (5)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 90s truck | 1996 Uzusi Hauler | 💵 |
| 10s truck | 2014 Uzusi Hauler II | 💵 |
| 90s van | 1998 Bombler Prairie 2500 | 💵 |
| 90s passenger van | 1998 Bombler Prairie Passenger | 💵 |
| 20s van, also as Transfer Passenger | 2022 Relco Transfer | 💵 |

**RVs, can be bought** (2)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 20s A-class | 2021 Northstar |  |
| 90s C-class | 1994 Pinnacle |  |

**Semi trucks** (3)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 80s vintage | 1985 Worthen Longhorn |  |
| 2000s day cab | 2006 Builton Dayhauler | 💵 |
| 20s full cab | 2022 Weightcarrier Summit | 💵 |

**Emergency** (3)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 90s van ambulance | 1997 Bombler Prairie Ambulance | 💵 |
| 20s van ambulance | 2022 Relco Transfer Ambulance | 💵 |
| 90s fire truck | 1994 National Responder | NPC only, no job |

**Buses** (3)

| Vehicle | Name in the game | Marks |
|---|---|---|
| 90s school bus | 1995 National Scholar | 💵 |
| 10s city bus | 2014 National Metroline | 💵 |
| 20s coach | 2021 Swebo Nordic | 💵 |

**Water** (10)

| Vehicle | Name in the game | Marks |
|---|---|---|
| Jet ski | Shiwazaki Splash |  |
| Sport jet ski | Shiwazaki Razor |  |
| Fishing boat | Pelican Angler |  |
| Small boat | Pelican Skiff |  |
| Small sports boat | Marlin Dart |  |
| Mid-size long sports boat | Marlin Javelin |  |
| Tourist ferry | Capitan Queen | 💵 |
| Small ambulance boat | Rescue Launch | 💵 |
| 20s luxury yacht | Luxury Yacht |  |
| 90s luxury yacht | Luxury Yacht Classic |  |

**Trailers** (6)

- One pickup trailer for cars and boats, which SUVs and vans can tow too.
- Four semi trailers for liquid, grain, containers and box cargo, all 💵.
- One **semi RV trailer**, the 2021 Pinnacle Grand, which can be bought and lived in.

**Changed on page 9:** the 2000s sedan no longer has a police version, and the 2020s sporty sedan no longer has a coupe version.

**Swapped brands**

| Real brand | In the game | | Real brand | In the game |
|---|---|---|---|---|
| RAM / Dodge | Buffalo | | Lamborghini | Bulloni |
| Ford | Relco | | Ferrari | Fuloni |
| Chevy | Solstice | | Aston Martin | Astrom |
| Cadillac | Dominator | | Bugatti | Exotica |
| Toyota | Crowna | | Isuzu | Uzusi |
| Land Rover | Rover | | Kenworth | Worthen |
| GMC | Bombler | | Peterbilt | Builton |
| Lincoln | Sultan | | Freightliner | Weightcarrier |
| Nissan | Shinta | | International | National |
| Lexus | Luxor | | Volvo | Swebo |
| Rolls-Royce | Elsor | | | |

The C-class RV is named Pinnacle and the A-class RV is named Northstar. Jet skis are Shiwazaki.

Vehicles can be repainted at a paint shop.

## 13. In-game phone

*(p3, p6)*

[Page 3](https://github.com/dewansa/game2/blob/claude/project-thread-99ey9t/docs/pages/page-3-settings-weather-phone.jpg)

The phone opens with C at any time, in cars too. It shows battery, signal and the time, and has a Home button. Raindrops land on it when it rains. Arrows switch between pages of apps.

| App | What it does |
|---|---|
| **Call** | Contacts with image, name and number. Jobs and other events add contacts. 911 is always there: choose police (for example, something illegal) or a paramedic (for example, low health). Fake calls cost a fee. |
| **ValueMart** (buying) | Properties, cars and more. Each has images, name, description, location, cost and a Buy button. |
| **Sell4Lots** (selling) | Scan an item. The description is already written, and the price is 60% of new. Someone buys it in 1 to 2 minutes. |
| **Camera** | Photo and video, zoom, view photos, flip camera. |
| **El Capitan Bank** | Balance, amount owed, 10% cashback, and loans of up to $100K, only with a job. |
| **RideLift** | Rides, described below. |
| **WebSurfer** | Browser, described below. |

### RideLift

- Choose **Standard**, **Comfort** or **Luxe**, each with a cost and a Get button.
- The next screen shows the car, the type of ride and its name, "Coming in 0–2 mins", and Cancel.
- A "Work at RideLift" ad appears on both screens, with "No thanks" and "Let's go!". To join, take a photo of your car. The photo app closes if the photo isn't of your car.

### WebSurfer

[Page 6](https://github.com/dewansa/game2/blob/claude/project-thread-99ey9t/docs/pages/page-6-phone-apps-build-steps.jpg)

| Site | What it does |
|---|---|
| **Elite Autos** | High-end cars and yachts, with images, name, cost, a short description and Purchase. |
| **Top Homes** | Mansions and top-level apartments only. Has Map and Buy tabs. The map shows their locations and **includes the exploration clouds**. |
| **EZmove** | Enter From and To, and the cost changes to match. Movers load your things into a truck and drive to the new house. |
| **Furnitri** | Modern furniture by type. Delivered by truck. |
| **PetGo** | Cats and dogs from shelters, with image, name, breed and cost. Delivered by van. |

## 14. Homes, jobs and ownership

*(p4, p5, p6)*

- The player starts in the old trailer park, with the 80s creaky pickup.
- About 10 homes can be bought and lived in, each with its own interior, designed by you in the map creator. RVs and the semi RV trailer can also be bought and have interiors, but don't count toward the 10.
- **Everything that is yours can be interacted with:** shopping carts, your couch, a pan on the countertop.
- **You can't take what isn't yours**, such as a neighbor's pot or a lawnmower from a shed.

Jobs that the pages point to: police officer, RideLift driver, and work with the 💵 vehicles, such as ambulance, bus, truck, van and ferry. The map creator adds more.

## 15. Map creator

*(p5, p6, p7, p8)*

A separate tool that you use to build the island the game takes place on. The finished map goes into the game, but **players can't edit the map as part of the game**.

- Place everything: cars, buildings, textures, and all sprites.
- Design the shape of the island.
- About 10 buyable homes. Each starts as an empty floor plan, where you add the inner walls and items.
- Many other buildings, including regular job locations and a paint shop. "NPC" buildings have no interior and can't be entered.
- Interiors for commercial buildings, RVs and trailers, including the semi RV trailer.
- Make neighborhoods, control traffic paths, and choose which NPCs appear there, for example with sliders for car age and for car type and luxury.
- Many textures: perfect grass, normal grass, dry grass, new road, older road, concrete road, patched road, and more.
- Many small street things: red curbs, street-name signs, newspaper boxes, mailboxes, and more. The plants are fine as they are.
- Better custom street design: turns, lanes, and the number of lanes.
- Select **any** object and type a description for me, to make jobs, NPCs and everything else easier.

💡 It works on a computer and on a phone, though a large map is easier to build on a computer. It has undo, saves as you work, and exports the map as a file that you send me.

### Typed jobs

You type what to do in the job, and it is "fulfilled" (p7). You can also select any object and give me a description (p8).

For example, select the pizza shop and type "pick up 5 pizzas and deliver them before they get cold, $20 each". The text is saved with the map. I then build it and you try it out. 💡 This has no running cost and lets a job do anything the game can do.

The alternative is an AI inside the map creator that builds the job the moment you type it. That needs a paid AI service and a server, and can only combine actions that already exist. It can be added later.

## 16. Settings

*(p2, p3)*

| Setting | Options |
|---|---|
| **Controls** | Change any key |
| **Graphics** | Low, Med (standard), High, Ultra |
| **Units** | mph or km/h |
| **Country** | USA by default. Choosing another country does nothing. |
| **Camera** | Option to keep it flat relative to the map |

| Level | Special graphics | Special sound |
|---|---|---|
| Low | Minimal | None |
| Med | Medium | Yes |
| High | High | 💡 Yes |
| Ultra | Maximum | Maximum |

---

## 17. Road rules and police

*(Feedback of January 1, 2027: "Make NPC driving realistic, and make road rules obey real life road rules. Police should pull over when there's actually a policeman that witnessed the situation.")*

The rules follow California traffic law, simplified. They are the same for the player and for NPC drivers.

### Signals

| Situation | Rule |
|---|---|
| Entering on green | Legal. You may finish crossing after the light changes. |
| Entering on yellow | Legal. Yellow lasts 3.5 seconds. |
| Entering on red | Not legal. What counts is the color at the moment the **front of the car** crosses the stop line, for the lane and direction you take. |
| Right turn on red | Legal after a full stop, when the way is clear. |
| Left on a round green light | Legal. You must let oncoming cars pass first. |
| Left from a turn-only lane | The arrow decides. |
| Between two greens | All sides are red for about a second, so that the crossing can empty. |

### Other rules

1. **Stop sign:** stop before the line, then go in the order of arrival. Cars on a street without a stop sign go first.
2. **Speed:** the posted limit. Police react from 15 mph over, held for more than 2 seconds.
3. **Side of the road:** keep right. Passing something that blocks the lane is fine.
4. **People on foot** always go first.
5. **Crash:** the driver who broke a rule, hit somebody from behind, or moved into somebody is at fault.

### NPC drivers

1. They see the player as a car like any other: in their lane, in the next lane, in a crossing, and on the way to a crossing.
2. They look along the line they will really drive, also in curves and turns, and they judge where the player will be in the next 2 seconds.
3. They keep a distance that lets them stop, and they check the next lane before they change lanes.
4. They don't pull out in front of the player, and they don't turn left across the player's way.
5. They don't enter a crossing that they can't leave.
6. They let police, ambulances and fire trucks with a siren pass.
7. **Target:** a player who drives by the rules is never hit by an NPC.

### Police

1. A stop needs a **witness**: a police car near enough (70 meters), looking that way, with no building in between. No witness, no stop.
2. The officer who saw it turns on the lights and **drives to the player**. There are no stops out of nowhere.
3. The player pulls over. The officer parks behind, then says what they saw and where.
4. The first two times are warnings. After that there is a fine.
5. Driving away costs more. If the officer loses sight of the player for long enough, it is over.
6. Nobody is stopped for a crash that somebody else caused.

### Clean driving record

The limo job needs 3 miles without a crash. Only crashes that are the player's fault count. Small touches below 9 mph don't count. A ticket sets the record back, a warning does not.

## 18. Safe places and saves

1. The game never puts the player somewhere they can't leave. Every jump (rides, UFO, races, the end of a job) lands on dry ground that is connected to the city.
2. Getting out of a boat only works next to a dock, a pier or a shore.
3. If the player is in deep water or on an island without a boat, a free **rescue boat** brings them back.
4. When a save is loaded, its position is checked. If it is open water, an island without a boat, outside the map or damaged, the player starts at home. Money, things, cars and progress stay.
5. Cars and boats in impossible places are brought to the nearest street or dock in the same way.

## 19. Changes after playing

Three pages and messages came after the game was first published. They win over the older text above.

| Date | What changed |
|---|---|
| December 30 | NPC cars mostly go straight. Traffic belongs on the big roads, and small streets stay clear. At a red light the player ends up in the middle of the line. Days are longer. The camera shows the next crossing. The normal zoom stays. |
| January 1 | Jobs pay more, and better jobs unlock. NPC cars fit the area. Only close cars are heard. Elite Autos sells supercars and no stripes. The phone has news and a live map that don't pause the game. The Super Marketplace replaces the old store app. Each lane has its own light. The GPS looks at traffic and shows the arrival time. |
| January 1, later | Sections 17, 18 and 20. |

## 20. Playtest list

Run before each new version. Automatic players do this many times with different random numbers.

- [ ] Press the action key at every kind of place, with every answer: no jump into water, off the map or into a wall.
- [ ] Get in and out of every vehicle, on land and at the dock.
- [ ] Start and stop every job at every step.
- [ ] Drive by the rules for 20 miles: no crash caused by an NPC, no police stop.
- [ ] Break each rule with and without a police car in sight.
- [ ] Load old saves, damaged saves, and saves in the sea.
- [ ] Computer and phone size.
