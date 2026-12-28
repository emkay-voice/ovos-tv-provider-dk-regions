# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-tv-provider-dk-regions/main/icon.png' card_color='#827717' width='50' height='50' style='vertical-align:bottom'/> Danish regional television

TV 2 Fyn, TV2 Bornholm, TV 2 Kosmopol, tvSyd and TV2 Østjylland, live, for [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv).
For those in Denmark. Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS with a screen that shows web pages.

"Play …" works with that alone. [ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) adds the rest of a television: "show …", "next channel", what is on, and other rooms.

This is an alpha. It is not made or approved by the stations.

## Examples

- "Vis TV 2 Fyn", "skift til Kosmopol", "næste kanal"

## You turn it on yourself

Install it, and then turn it on in the control panel under *Television → Providers*. It is off until you do, because there is something to
judge first. These stations must, by their public service contracts for 2024-2026, stream their channel free on their own platform. But they
reserve all rights to what is on their sites, and say nothing about showing it elsewhere. So this provider

- plays the same streams as the stations' own pages, unchanged and with the sender's name,
- records nothing and passes nothing on,
- has no channels outside Denmark.

Whether that is all right for you is yours to judge. We are not lawyers, and this is not legal advice. If a station would rather not have it
used like this, please open an issue.

## Without the control panel

This provider is turned on in the television's settings,
`~/.config/mycroft/media_providers/tv.json`, by its name `dk-regions` in `accepted`. It has no other
settings.

First read what the stations' terms keep, in [You turn it on yourself](#you-turn-it-on-yourself) above. Turning it on means you
have read and accept them:

```json
{
  "accepted": ["dk-regions"]
}
```

Make the file if it isn't there. If it is, add your line inside its `{ }` and keep the rest. If there already is
an `accepted`, add the name to its list. Restart OpenVoiceOS afterwards. Take the name out of the list to turn it off again.

## Who isn't here, and why

Read on 27 December 2026.

| Station | Why not |
|---|---|
| TV2 Nord, TV2 ØST, TV MIDTVEST | Private users may embed their videos, but only in the station's own player, with its embed function. The live channel has none, and their pages may not be shown in others' frames |
| Kanal Hovedstaden | its site is closed |

**No programmes to ask for.** The TV guides have a "TV 2/Fyn" and so on, but that is TV 2 with the region's news in it, not the channel the
station streams on its own site. A station can change the address of its stream; then the channel is dark until it is changed here.

## Languages

The terms are explained in Emkay's 14 languages; everything except English and Danish is machine translated.

## Tags

#television #danish #regional #emkay

## Questions and ideas

Ask or share an idea in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-tv-provider-dk-regions/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen. That is the provider; the channels and
what they send are the stations'.
