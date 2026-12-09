package de.meik.tvparacarmen

import de.meik.tvparacarmen.data.ChannelParser
import de.meik.tvparacarmen.data.EpgParser
import de.meik.tvparacarmen.data.Genres
import de.meik.tvparacarmen.data.Programme
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.StringReader

class ParserTest {

    // Nachbau des TDTChannels-Formats (countries → ambits → channels → options)
    private val channelsJson = """
    {
      "license": {"source": "https://github.com/LaQuay/TDTChannels"},
      "epg": {"json": "https://www.tdtchannels.com/epg/TV.json"},
      "countries": [
        {"name": "Spain", "ambits": [
          {"name": "Generalistas", "channels": [
            {"name": "La 1", "web": "https://www.rtve.es", "logo": "https://x/la1.png", "epg_id": "La1.TV",
             "options": [
               {"format": "m3u8", "url": "https://a/la1.m3u8", "geo2": null, "res": "HD", "lang": null},
               {"format": "m3u8", "url": "https://b/la1.m3u8", "geo2": null, "res": null, "lang": null}
             ],
             "extra_info": ["GEO"]},
            {"name": "Canal YT", "web": null, "logo": null, "epg_id": null,
             "options": [{"format": "youtube", "url": "https://youtube.com/x", "geo2": null}],
             "extra_info": []},
            {"name": "Sin stream", "options": [], "extra_info": []},
            {"name": "Antena 3", "web": "https://www.atresplayer.com/directos/antena3/", "logo": "https://x/a3.png",
             "epg_id": "Antena3.TV", "options": [], "extra_info": ["EXTA", "GEO"]}
          ]},
          {"name": "Informativos", "channels": [
            {"name": "La 1", "options": [{"format": "m3u8", "url": "https://dup"}]},
            {"name": "ETB Kirolak", "referer": "https://kirolakeitb.eus/", "epg_id": "ETB.TV",
             "options": [{"format": "m3u8", "url": "https://k.m3u8"}], "extra_info": ["EVT", "REF"]}
          ]}
        ]},
        {"name": "Andorra", "ambits": [
          {"name": "General", "channels": [{"name": "ATV", "options": [{"format":"m3u8","url":"https://atv"}]}]}
        ]}
      ]
    }
    """.trimIndent()

    @Test
    fun parsesOnlySpainAndDedupes() {
        val channels = ChannelParser.parse(StringReader(channelsJson))
        assertEquals(listOf("La 1", "Canal YT", "Antena 3", "ETB Kirolak"), channels.map { it.name })
    }

    @Test
    fun channelFields() {
        val la1 = ChannelParser.parse(StringReader(channelsJson)).first()
        assertEquals("Generalistas", la1.ambit)
        assertEquals("La1.TV", la1.epgId)
        assertTrue(la1.isGeoBlockedHint)
        assertEquals(listOf("https://a/la1.m3u8", "https://b/la1.m3u8"), la1.playableUrls)
        assertNull(la1.referer)
    }

    @Test
    fun youtubeAndReferer() {
        val list = ChannelParser.parse(StringReader(channelsJson))
        val yt = list.first { it.name == "Canal YT" }
        assertTrue(yt.playableUrls.isEmpty())
        assertEquals("https://youtube.com/x", yt.youtubeUrl)
        assertNull(yt.logo)
        assertEquals("https://kirolakeitb.eus/", list.first { it.name == "ETB Kirolak" }.referer)
    }

    @Test
    fun webOnlyChannelIsKept() {
        val a3 = ChannelParser.parse(StringReader(channelsJson)).first { it.name == "Antena 3" }
        assertTrue(a3.isWebOnly)
        assertEquals("Antena3.TV", a3.epgId)
        assertFalse(ChannelParser.parse(StringReader(channelsJson)).first().isWebOnly)
    }

    private val epgJson = """
    [
      {"name": "La1.TV", "events": [
        {"hi": 2000, "hf": 3000, "t": "Telediario", "d": "Noticias", "g": "NEWS", "c": "https://c"},
        {"hi": 1000, "hf": 2000, "t": "Mañana", "g": "ENTERTAINMENT"},
        {"hi": 100, "hf": 200, "t": "Muy antiguo"},
        {"hi": 9000, "hf": 9500, "t": "Muy tarde"},
        {"hi": 3000, "hf": 4000, "t": "", "g": null}
      ]},
      {"name": "Otro.TV", "events": [{"hi": 2000, "hf": 3000, "t": "X"}]},
      {"events": [{"hi": 2000, "hf": 3000, "t": "Sin id"}], "name": "ETB.TV", "extra": {"a": [1,2]}}
    ]
    """.trimIndent()

    @Test
    fun epgFiltersWindowAndSorts() {
        val epg = EpgParser.parse(StringReader(epgJson), fromS = 500, toS = 5000, wantedIds = setOf("La1.TV", "ETB.TV"))
        assertEquals(setOf("La1.TV", "ETB.TV"), epg.keys)
        val la1 = epg.getValue("La1.TV")
        assertEquals(listOf("Mañana", "Telediario"), la1.map { it.title })
        assertEquals("NEWS", la1[1].genre)
        assertEquals("Noticias", la1[1].description)
    }

    @Test
    fun programmeHelpers() {
        val p = Programme("x", 1000, 2000, "T", null, "FILM", null)
        assertTrue(p.isOnAir(1500))
        assertFalse(p.isOnAir(2000))
        assertEquals(0.5f, p.progress(1500), 0.001f)
        assertEquals("x|1000", p.key)
        assertEquals("Cine", Genres.label("FILM"))
        assertEquals("Reality", Genres.label("REALITY"))
        assertNull(Genres.label(null))
    }
}
