# Amber

A minimal [Spicetify](https://spicetify.app) theme for the Spotify desktop client. It keeps Spotify's stock dark look and changes two things:

- Spotify green becomes the amber from [FoxOne](https://github.com/Firnschnee/FoxOne): `#fabd2f` for text and icons, `#d79921` for surfaces, `#ffda85` for hover.
- The purple header of Liked Songs (`#5038a0`) becomes a neutral dark grey, `#242424`.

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
- `Amber/user.css`: the parts `color.ini` cannot reach. Spotify hard-codes the hover and pressed shades of its accent buttons, and it sets the Liked Songs colour as an inline style at runtime.

## Known gaps

- The picture-in-picture mini player has its own stylesheet with green hard-coded and stays green.
- A few translucent green hover tints may remain.

## License

[MIT](LICENSE)
