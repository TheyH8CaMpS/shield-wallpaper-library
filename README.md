# Shield Wallpaper Library

A 55-image photographic collection for Projectivy Premium + Overflight on NVIDIA Shield TV, with 34 everyday photos and 21 team photos for the Dodgers, Raiders and Lakers.

## Current status

The `overflight.json` feed is committed. No other repository should be altered. There are no actual photos stored here: the feed references external image URLs.

## First-time setup

1. Open this URL in a signed-out/incognito browser to verify public access:
   https://raw.githubusercontent.com/TheyH8CaMpS/shield-wallpaper-library/main/overflight.json
2. Install **Overflight (Projectivy Plugin)** from Google Play on the Shield (Projectivy Premium required).
3. In Projectivy: Settings → Appearance → Wallpaper → Overflight, then open provider settings and set the custom JSON/media source URL to the raw link above.
4. Configure rotation and HTTP/media cache interval as desired. Refresh/restart the provider if edits aren't immediately visible.

## Maintain the collection

Keep `overflight.json` as a plain JSON array with one object per photo. Projectivy and Overflight use the four original fields. Ravine can use the tags to choose photos for Home. Include the tags on new photos and open a pull request to check the feed.

| Field | Meaning and allowed values |
| --- | --- |
| `location` | The existing nonempty display group, such as `Landscape` or `Dodgers`. |
| `title` | A nonempty display title. |
| `author` | A nonempty public photo credit. |
| `url_img` | An absolute HTTPS image link. |
| `id` | A unique, stable slug made of lowercase letters, digits and single hyphens between words. Keep it when editing the title or image link. |
| `mood` | `moody-green`, `vibrant-green`, `landscape`, `la-culture`, `team`, `warm-earth`, `winter`, `desert` or `blue`. |
| `season` | Use `any` for year-round rotation, one of `winter`, `spring`, `summer`, `fall`, or an array of distinct seasons such as `["spring", "summer"]`. These are display seasons. |
| `time` | `any`, `day` or `night`, indicating when to show the photo. |
| `team` | Team photos only. Use `dodgers`, `lakers` or `raiders`. Omit on everyday photos. |
| `moment` | Required with `team`. Use `any`, `pregame`, `game` or `win`. Omit on everyday photos. |
| `added` | The calendar date the photo first appeared in the feed, in `YYYY-MM-DD` format. Keep it when editing an existing photo. |

For example, an everyday photo can appear in two seasons.

```json
{
  "location": "Landscape",
  "title": "Forest",
  "author": "Photographer",
  "url_img": "https://example.org/forest.jpg",
  "id": "forest",
  "mood": "landscape",
  "season": ["spring", "summer"],
  "time": "day",
  "added": "2026-10-27"
}
```

Run `python3 scripts/check_feed.py` to validate the feed locally. Pass a file path to check a draft feed. Run `python3 -m unittest discover -s tests -v` for the validator tests. Both checks run on pull requests using only local JSON.

## Caveats

- Some Wikimedia Commons images are of sports teams. Verify each original image's license and its attribution conditions before redistributing or printing.
- Image URLs belong to the original hosts and could change. A request for 3840 × 2160 pixels is not a guarantee that the original contains native 4K detail.
- This repository does not contain photography binaries, secrets, app code, or files from the user's other projects.
- For a fully offline option, download and keep selected original full-resolution JPG files in a Shield folder, then use Projectivy's built-in user-defined folder wallpaper mode.

## Team photo credits (added 2026-11-19)

From Wikimedia Commons, chosen by the owner for Ravine's game-day wallpapers. Each is used under the license shown; follow the link for the source and license terms.

| Team | Title | Photographer · license | Source |
|---|---|---|---|
| Dodgers | Fernando, 1986 | Marsha Traeger, Los Angeles Times · CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Fernando_Valenzuela_pitching,_1986.jpg) |
| Dodgers | World Series at the Coliseum, 1959 | ievenlostmycat · CC BY 2.0 | [Commons](https://commons.wikimedia.org/wiki/File:LA_Coliseum_1959_World_Series.jpg) |
| Dodgers | Top deck at night | DukeOfDelTaco · CC BY-SA 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Dodger_Stadium_from_Top_Deck_night_2021-06-28.jpg) |
| Dodgers | NLCS fireworks, 2016 | Arturo Pardavila III · CC BY 2.0 | [Commons](https://commons.wikimedia.org/wiki/File:Photo_of_the_Day_Project,_Oct._18,_2016-_Fireworks_go_off_as_the_American_flag_is_unfurled_prior_to_Game_3_of_the_NLCS_at_Dodger_Stadium._(30343562521).jpg) |
| Dodgers | Evening at the Ravine | Sharon Mollerus · CC BY 2.0 | [Commons](https://commons.wikimedia.org/wiki/File:Evening_at_Dodger_Stadium_(3669995987).jpg) |
| Lakers | Magic at the rally, 1980 | Jayne Kamin, Los Angeles Times · CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Magic_Johnson_at_Lakers_NBA_championship_rally.jpg) |
| Lakers | Championship parade, 1982 | Rick Meyer, Los Angeles Times · CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Los_Angeles_Lakers_1982_NBA_Championship_parade.jpg) |
| Lakers | The Forum, 1984 | Rick Meyer, Los Angeles Times · CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Aerial_view_of_the_Forum_and_Hollywood_Park.jpg) |
| Lakers | City Hall for Kobe, 2020 | Office of Los Angeles Mayor · Public domain | [Commons](https://commons.wikimedia.org/wiki/File:LA_City_Hall_in_purple_and_gold_for_Kobe_Bryant_(1).jpg) |
| Lakers | Championship parade, 2010 | David Bailey · CC BY 2.0 | [Commons](https://commons.wikimedia.org/wiki/File:2010_Lakers_parade.jpg) |
| Lakers | Kobe, 2008 | Stephanie Young Merzel · CC BY 2.0 | [Commons](https://commons.wikimedia.org/wiki/File:Kobe_Bryant_2008.jpg) |
| Raiders | L.A. Coliseum, 1987 | Thomas Kelsey, Los Angeles Times · CC BY 4.0 | [Commons](https://commons.wikimedia.org/wiki/File:Aerial_view_of_Los_Angeles_Memorial_Coliseum,_1987.jpg) |
| Raiders | Allegiant, Super Bowl LVIII | U.S. Customs and Border Protection · Public domain | [Commons](https://commons.wikimedia.org/wiki/File:Allegiant_Stadium_Street_View_on_Super_Bowl_LVIII.jpg) |
| Raiders | Oakland Coliseum | BrokenSphere · CC BY-SA 3.0 | [Commons](https://commons.wikimedia.org/wiki/File:Oakland_Coliseum_field_from_Mt._Davis.JPG) |
| Raiders | Battle of the Bay, 2008 | John Martinez Pavliga · CC BY 2.0 | [Commons](https://commons.wikimedia.org/wiki/File:Raiders_vs._Niners.jpg) |

## Everyday photo credits (added 2026-12-05)

| Title | Photographer | License | Source |
| --- | --- | --- | --- |
| Laurel trees in the fog, Madeira | Dietmar Rabich | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Fanal_(Madeira,_Portugal),_Lorbeerwald_--_2025_--_1532.jpg>) |
| Old laurel at Fanal | Dietmar Rabich | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Fanal_(Madeira,_Portugal),_Lorbeerwald_--_2025_--_1546.jpg>) |
| Fanal forest in fog | Ximonic (Simo Räsänen) | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Foggy_Fanal_forest_in_Seixal,_Porto_Moniz,_Madeira,_2023_May.jpg>) |
| Sun through the bush, New Zealand | Michal Klajban | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Sun_getting_through_fog_in_the_New_Zealand_bush,_Bryant_Range.jpg>) |
| Beechwood at Planken Wambuis | Agnes Monkelbaan | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Wandelen_over_de_Planken_Wambuis_vanuit_Mossel_069_A.jpg>) |
| Forest steps on Hallasan | Basile Morin | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Wooden_staircase_steps_in_the_forest_of_Hallasan_Park_Eorimok_Trail_at_dusk_on_Jeju_Island_in_South_Korea.jpg>) |
| Giant sequoias from below | Tuxyso | CC BY-SA 3.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Giant_sequoias_in_Sequoia_National_Park_2013.jpg>) |
| Forested hills in fog | W.carter | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Forested_hills_in_Lysekil_in_fog_-_B%26W.jpg>) |
| November fog on the Uetliberg | Kuhnmi | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Baumsilhouetten_am_Uetliberg_mit_Novembernebel_und_Sonnenstrahlen.jpg>) |
| Trees at sunrise | Dietmar Rabich | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:D%C3%BClmen,_Umland_--_2014_--_7056.jpg>) |
| Morning fog on Kakerdaja bog | Abrget47j | CC BY-SA 3.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Hommikune_udu_Kakerdaja_rabas.jpg>) |
| Rails through morning light | Dietmar Rabich | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:D%C3%BClmen,_B%C3%B6rnste,_Eisenbahnlinie_Dortmund-Enschede_--_2015_--_9918.jpg>) |
| Loch Tummel reflections | Eric Kilby | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Foggy_Reflections_-_Loch_Tummel.jpg>) |
| Watzmann above the fog | Jörg Braukmann | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Watzmann_(Stangga%C3%9F).jpg>) |
| Burabay in winter | Казбеков Нуржан Есенгельдиевич | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Burabay_winter.jpg>) |
| Winter forest at Techelsberg | Johann Jaritz | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Techelsberg_Sankt_Martin_Winterwald_31012015_750.jpg>) |
| Taganay in winter | Евгений774 | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:%D0%97%D0%B8%D0%BC%D0%BD%D0%B8%D0%B9_%D0%A2%D0%B0%D0%B3%D0%B0%D0%BD%D0%B0%D0%B9.jpg>) |
| Amargosa Opera House | Tuxyso | CC BY-SA 3.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Amargosa_Opera_House_01_2013.jpg>) |
| Mount Shasta over Lake Siskiyou | Radomianin | CC BY-SA 4.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Mount_Shasta,_Lake_Siskiyou,_SW_view.jpg>) |
| Tunnel View, Yosemite | Diliff | CC BY-SA 3.0 | [Commons](<https://commons.wikimedia.org/wiki/File:Tunnel_View,_Yosemite_Valley,_Yosemite_NP_-_Diliff.jpg>) |
