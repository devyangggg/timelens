#!/usr/bin/env python3
"""Render the original planned timeline with readable dates and external labels."""
import csv
from datetime import datetime
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((ROOT / 'docs/gantt/plan.csv').open()))
fig, ax = plt.subplots(figsize=(11.7, 8.3))
fig.subplots_adjust(left=.26, right=.98, top=.90, bottom=.17)
colors = {'Analysis': '#2563a3', 'Design': '#6574a5', 'Prototype': '#168079', 'Evaluation': '#ad6332'}
for i, row in enumerate(rows):
    start, end = (datetime.fromisoformat(row[key]) for key in ('start', 'end'))
    ax.barh(i, (end-start).days, left=mdates.date2num(start), height=.58,
            color=colors[row['phase']], zorder=3)
ax.set_yticks(range(len(rows)), [r['task'] for r in rows], fontsize=10)
ax.invert_yaxis()
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
ax.tick_params(axis='y', length=0, pad=12)
ax.tick_params(axis='x', labelsize=9)
ax.set_xlim(datetime(2026,8,22), datetime(2026,11,1))
ax.grid(axis='x', color='#dfe4eb', linewidth=.8, zorder=0)
ax.spines[['top', 'right', 'left']].set_visible(False)
ax.set_xlabel('Planned dates · 2026 (bar end dates are exclusive)', labelpad=12)
fig.suptitle('TimeLens AI — Original Project Plan', x=.26, y=.97, ha='left', fontsize=18, weight='bold')
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=c,label=k) for k,c in colors.items()], ncols=4,
          frameon=False, loc='upper left', bbox_to_anchor=(0,-.10), fontsize=9)

fig.savefig(ROOT/'docs/gantt/gantt.pdf')
fig.savefig(ROOT/'docs/gantt/gantt.png', dpi=180)
