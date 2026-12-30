# HLS PRO audio

Plain static files, no build step. `audio.js` plays everything listed in `manifest.json`. Unknown names are silent.

```js
import { GameAudio } from './audio/audio.js';
const audio = new GameAudio({ base: './audio/' });
addEventListener('pointerdown', () => audio.unlock()); addEventListener('keydown', () => audio.unlock()); // keep both: phones need a tap

audio.update(dt, { x, y, zoom, indoors, inVehicle });              // every frame; meters, y down
audio.play('door.open', { x, y, volume, pitch });                  // one sound, random variation. Leave out x, y for interface sounds
const tv = audio.play('tv', { x, y }); tv.set({ x, y }); tv.stop(); // sounds that loop play until stop()
audio.step({ x, y, surface, running });                            // once per footfall
const e = audio.engine('v01');                                     // vehicle ids as in docs/vehicles.json
e.set({ x, y, speed, throttle, surface, slip, wet, on, mine });    // every frame. speed m/s, throttle/slip/wet 0..1, mine: the player's vehicle, rpm optional
e.stop(); audio.startEngine('v01', { x, y }); audio.horn('v01', { x, y });
audio.ambient({ time: 'day', rain, wind, coast, harbor, city, nature, roof }); // 0..1 each. time: sunrise, day, sunset, night. roof: 'house', 'metal' or null. level: 0 turns all of it off
audio.music('explore_day');                                        // crossfades; null stops
audio.setVolume('music', .5); audio.setQuality('med'); audio.suspend(); audio.resume();
```

- Seagulls, dogs, planes, thunder and raindrops on metal happen by themselves from `ambient`. Turn off with `randomLife: false`.
- Only the nearest engines are played (6 on Med), so every car can have one.
- About 3 MB loads after the first tap. Beds, loops and music load when first needed.
- `CREDITS.md` lists sources and licenses. Players must be able to see the credits for the music and the CC BY sounds.
- Surfaces for steps: concrete (also asphalt, road), grass, dirt, gravel, sand, wood, tile, carpet, metal, water.
- Loop points in the manifest are seconds. Always loop between them, because the ends of an mp3 are padded.
