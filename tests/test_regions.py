from ovos_media_provider_tv.provider import fits
from ovos_tv_provider_dk_regions import RegionsProvider

LANGS = ["ca-ES", "da-DK", "de-DE", "en-US", "es-ES", "eu-ES", "fr-FR", "gl-ES", "it-IT", "nb-NO", "nl-NL", "pt-BR", "pt-PT", "sv-SE"]


def test_the_channels_in_denmark_only():
    channels = RegionsProvider().channels("da-DK", "DK")
    assert [c.id for c in channels] == ["fyn", "bornholm", "kosmopol", "syd", "ostjylland"] and not any(fits(c) for c in channels)
    assert all(c.url.endswith(".m3u8") and not c.listing for c in channels)
    names = [n for c in channels for n in c.says]
    assert len(names) == len(set(names)) and all(n == n.lower() for n in names)
    assert RegionsProvider().channels("da-DK", "SE") == [] == RegionsProvider().channels("en-US", "US")


def test_terms_in_every_language():
    assert sorted(RegionsProvider.terms) == LANGS and all("Bornholm" in t for t in RegionsProvider.terms.values())
