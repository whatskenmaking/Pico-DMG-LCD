This repository contains the source code for the Raspberry Pi Pico GameBoy LCD demo that I showed in my "Screen Mods Exposed" video:

[![Video](https://img.youtube.com/vi/Q3DdKJIdbBk/maxresdefault.jpg)](https://www.youtube.com/watch?v=Q3DdKJIdbBk)

## The Circuit

I'll draw up a proper schematic when I get a chance, but here are the high-level connections:

### SPI Display

| Display | Pico |
|----|----|
| VCC | 3.3v |
| GND | GND |
| DIN | GP19 |
| CLK | GP18|
| CS | GP17 |
| DC | GP20 |
| RST| GP15 |
| BL | GP10 |

### DMG-01

| Signal | GameBoy LCD Connector | Pico |
|--------|-----------------------|------|
| GND | Pin 21 | GND |
| Pixel Clock | Pin 14 | GP2 |
| Data 0 | Pin 15 | GP3 |
| Data 1 | Pin 16 | GP4 |
| Vertical Sync | Pin 12 | GP5 |

*Note:* The GameBoy uses 5v logic and the Pico uses 3.3v logic for it's GPIO. Because of this, you should refrain from connecting the GB directly to the Pico. For the demo, I just used a simple voltage divider with resistors on the GB's pixel clock, data lines, and v-sync. It's not an ideal solution, but works in a pinch for a demo. If you want to turn this into a more permanent screen mod, you'd be better off with proper level shifters.