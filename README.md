# Amber

A minimal [Spicetify](https://spicetify.app) theme for the Spotify desktop client. It keeps Spotify's stock dark look and changes three things:

- Spotify green becomes the amber from [FoxOne](https://github.com/Firnschnee/FoxOne): `#fabd2f` for text and icons, `#d79921` for surfaces, `#ffda85` for hover.
- Page headers lose their cover-derived colour: Liked Songs purple and the colour Spotify extracts from every other cover become a neutral dark grey, `#242424`. This covers the header, the action bar below it and the sticky top bar. Header images stay.

- Lyrics, in the full view and the sidebar card, lose their per-track colours: `#242424` background, amber text (current line full, sung lines 70 %, upcoming lines 45 %).

Everything else (backgrounds, text, cards) stays at Spotify's defaults.

## Install

Requires Spicetify. Tested with Spicetify 2.46.7 and Spotify 1.3.13 on Windows.

1. Copy the `Amber` folder into Spicetify's `Themes` folder. Run `spicetify path userdata` to find it. On Windows it is usually `%APPDATA%\spicetify\Themes`.
2. Activate and apply the theme:

```powershell
spicetify config current_theme Amber color_scheme Amber
```

```powershell
spicetify apply
```

After a Spotify update the theme is gone from the client until you run `spicetify backup apply`.

## Files

- `Amber/color.ini`: Spicetify's default colour scheme with the two greens replaced.
- `Amber/user.css`: the parts `color.ini` cannot reach. Spotify hard-codes the hover and pressed shades of its accent buttons, sets the Liked Songs colour as an inline style at runtime, and draws the "now playing" equaliser as a green GIF. The theme swaps that GIF for an amber copy embedded as a data URI.
- `tools/recolor_equaliser.py`: regenerates the amber equaliser from Spotify's own files by editing the GIF's colour table. Run it with the path to `Spotify\Apps\xpui\images` and paste the output into `user.css`.

## Known gaps

- The picture-in-picture mini player has its own stylesheet with green hard-coded and stays green.
- A few translucent green hover tints may remain.

## License

[MIT](LICENSE)
