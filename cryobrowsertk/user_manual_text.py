from platform import system

from .fetcher import LOOKBACK
from .version import NAME

if system() == 'Darwin':
    ZOOM_KEY = '⌘'
    SETTINGS = f'{NAME} > Settings'
    CACHE_FOLDER = 'File > Open cache folder'
else:
    ZOOM_KEY = 'Ctrl'
    SETTINGS = 'Tools > Options'
    CACHE_FOLDER = 'Tools > Open cache folder'

CHAPTERS = (
    ('Getting started', f'''
{NAME} finds sea ice charts from national ice services, downloads them and lets you study them up close. You need an internet connection to find and download charts.

1. Click a date in the calendar. The app searches the ticked sources for charts of that day.
2. Thumbnails appear under **Available charts** as the charts are downloaded.
3. Click a thumbnail to open the chart in the **Chart browser**.

The bar at the bottom of the window shows what the app is doing.

**Not for navigation.** The charts are shown for information only. For navigation, use the official products of the ice services themselves.
'''),
    ('Choosing a date', f'''
Use **‹** and **›** to go back or forward a month, and **«** and **»** for a year. The numbers on the left are week numbers. Dates in the future cannot be chosen.

Many charts are not published every day. Some come out once a week or less often, so a single day may show only a few charts.

Tick **Show latest charts up to this date** to see the most recent version of each chart instead. The app then looks back up to {LOOKBACK} days from the date you chose. The date in a chart's file name tells you how old it is.
'''),
    ('Sources', '''
A source is a website the app gets charts from. Untick the ones you do not need, which also makes searching faster. **All** and **None** tick or untick every source at once.

- **cryo.met.no:** Norwegian Meteorological Institute. European Arctic and Baltic, and the Antarctic Peninsula and Weddell Sea in season.
- **ice.aari.aq:** Russian, US and Norwegian ice services together. Antarctica.
- **wdc.aari.ru:** Arctic and Antarctic Research Institute, Russia. The whole Arctic and the Northern Sea Route. Usually weekly.
- **noaadata.apps.nsidc.org:** National Snow and Ice Data Center, US. Arctic and Antarctic overviews from satellite data.
- **ice-glaces.ec.gc.ca:** Canadian Ice Service. Canadian Arctic, Baffin Bay, Hudson Bay, eastern Canada, Great Lakes and Alaska.
- **download.dmi.dk:** Danish Meteorological Institute. Greenland.
- **usicecenter.gov:** US National Ice Center. Antarctica.
- **hidro.gob.ar:** Naval Hydrographic Service, Argentina. Antarctic Peninsula and Weddell Sea. Off when the app starts, because its terms do not allow use in other software without permission.
'''),
    ('Zones', '''
Zones are the areas the charts cover. Untick a zone to hide charts you are not interested in.

The number after a zone is the number of charts found there. A chart that covers several zones is counted in each of them, and it stays visible as long as at least one of its zones is ticked.

The Kara, Laptev and East Siberian Seas are part of **Arctic Ocean**.
'''),
    ('Viewing a chart', f'''
- **Zoom:** scroll over the chart, or use **−** and **+**. You can zoom from 10% to 200%.
- **Move around:** drag the chart.
- **Fit to window:** click **Fit**.
- **Actual size:** click **1:1**.
- **Switch between the two:** double-click the chart.

Keyboard shortcuts:

- **{ZOOM_KEY} =** zooms in
- **{ZOOM_KEY} -** zooms out
- **{ZOOM_KEY} 0** fits the chart to the window
- **{ZOOM_KEY} 1** shows it at actual size

The line below the chart shows where the file is stored, its size in pixels and its file size.
'''),
    ('Reading a chart', '''
Each ice service uses its own colors and symbols, so always check the legend on the chart itself. Most charts show one of these:

- **Concentration:** how much of the sea is covered by ice, usually in tenths. 1/10 is mostly open water and 10/10 is completely covered. File names often contain **ct**, **conc** or **Concentration**.
- **Stage of development:** how old the ice is, which also indicates how thick it is, from new ice to ice that has survived a summer. File names often contain **sd** or **Stage**.
- **Extent:** where there is ice and where there is not. File names contain **extn**.

Fast ice is ice attached to the coast. It does not drift.
'''),
    ('Stored charts', f'''
Downloaded charts are kept on your computer, so a chart you have seen before opens faster and is not downloaded again.

- To see or copy the files, choose **{CACHE_FOLDER}**.
- To free up space, choose **{SETTINGS}** and click **Clear cache**. This deletes all stored charts immediately. Copy any charts you want to keep first.
'''),
    ('Troubleshooting', '''
**No charts appear.** There may be no charts for that day. Tick **Show latest charts up to this date**, and check that the right sources and zones are ticked.

**A chart for today is missing.** It may not be published yet. Click the date again later to search again.

**"Could not fetch" appears at the bottom.** A source or chart could not be reached. Check your internet connection, then click the date again. If only one source fails, its website may be down for a while. The other sources keep working.

**Searching takes long.** Untick the sources you do not need. **Show latest charts up to this date** also takes longer, because the app searches more days.
'''),
)
