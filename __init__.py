# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Danish regional television for ovos-skill-tv, live, for those in Denmark: the TV 2 regions that show their channel on their own
site and say nothing against its being shown elsewhere.

The streams are the ones the stations' own pages play, open to anybody. The stations reserve their rights, so this provider is off
until the user has read that and turned it on (`terms`). TV2 Nord, TV2 ØST and TV MIDTVEST are not here: see README.md.
"""
import json
from pathlib import Path

from ovos_skill_tv.provider import STREAM, Channel, TVProvider

JW = "https://cdn.jwplayer.com/live/broadcast/"
#: (id, name, what else it may be called, the stream, the station's own page, its name in the Danish TV guide)
CHANNELS = (
    ("fyn", "TV 2 Fyn", ["tv 2 fyn", "tv2 fyn", "tv to fyn", "tv fyn"], JW + "igp9r9oc.m3u8", "https://www.tv2fyn.dk/live-tv", "Regional - TV 2/Fyn"),
    ("bornholm", "TV2 Bornholm", ["tv2 bornholm", "tv 2 bornholm", "tv to bornholm", "tv bornholm"], JW + "vvNWt4O9.m3u8",
     "https://www.tv2bornholm.dk/live-tv", "Regional - TV 2/Bornholm"),
    ("kosmopol", "TV 2 Kosmopol", ["tv 2 kosmopol", "tv2 kosmopol", "tv to kosmopol", "kosmopol", "tv 2 lorry"],
     "https://content.jwplatform.com/live/broadcast/P9pBJPnp.m3u8", "https://www.tv2kosmopol.dk/live", "TV 2 Kosmopol"),
    ("syd", "tvSyd", ["tvsyd", "tv syd", "tv 2 syd"], JW + "bcZFHqNK.m3u8", "https://www.tvsyd.dk/live-tv", "Regional - TV Syd"),
    ("ostjylland", "TV2 Østjylland", ["tv2 østjylland", "tv 2 østjylland", "tv to østjylland", "tv østjylland"],
     "https://livecdn.euw1-0005.jwplive.com/live/sites/nkFvCoRA/media/y6u3VSWN/live.isml/.m3u8", "https://www.tv2ostjylland.dk/live-tv",
     "Regional - TV 2 / Østjylland"))


class RegionsProvider(TVProvider):
    name, title = "dk-regions", "TV 2-regionerne"
    terms = json.loads((Path(__file__).parent / "terms.json").read_text(encoding="utf-8"))

    def channels(self, lang, country):
        if country != "DK":                      # what they may send elsewhere isn't said
            return []
        return [Channel(id=id_, name=name, kind=STREAM, sender=name, says=says, url=url, site=page, any_language=False, listing=("DK", listed),
                        why="The station's own live stream, open to anybody on its site; the user has read that it reserves its rights and judges it")
                for id_, name, says, url, page, listed in CHANNELS]
