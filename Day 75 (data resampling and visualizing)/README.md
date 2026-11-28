# Day 75 – Data Analysis with Pandas & Matplotlib

## Learning Points & Summary

In this lesson, we covered how to:

### 1. Descriptive Statistics with `.describe()`

Use `.describe()` to quickly generate summary statistics for a DataFrame or Series.

```python
df.describe()
```

For numerical columns, this typically includes:
- `count` – Number of non-null values
- `mean` – Average
- `std` – Standard deviation
- `min` – Minimum value
- `25%`, `50%`, `75%` – Quartiles
- `max` – Maximum value

### 2. Resampling Time-Series Data

Use `.resample()` to change the frequency of time-series data, making datasets with different time intervals easier to compare.

```python
df.resample('M').mean()
```

Common frequencies include:
- `'D'` – Daily
- `'W'` – Weekly
- `'M'` – Monthly
- `'Y'` – Yearly

**Note:** Resampling requires a date/time-based index, usually a `DatetimeIndex`. The aggregation method (such as `.mean()` or `.sum()`) determines how values are combined.

### 3. Styling Date Axes with `matplotlib.dates`

Use `matplotlib.dates` locators to control how dates appear along a chart's timeline.

```python
import matplotlib.dates as mdates

ax.xaxis.set_major_locator(mdates.YearLocator())
```

This example places major tick marks at yearly intervals.

### 4. Counting Missing Values

Use `.isna().values.sum()` to count the total number of missing (`NaN`) values in a DataFrame.

```python
df.isna().values.sum()
```

### 5. Changing Chart Resolution with `dpi`

Use `dpi` (dots per inch) to control the resolution of a Matplotlib figure.

```python
plt.figure(figsize=(12, 6), dpi=300)
```

A higher DPI produces a higher-resolution image.

### 6. Line Styles and Markers

Customize the appearance of chart lines using different line styles and markers.

**Line styles:**
- `'-'` – Solid
- `'--'` – Dashed
- `'-.'` – Dash-dot
- `':'` – Dotted

**Markers:**
- `'o'` – Circle
- `'^'` – Triangle
- `'s'` – Square
- `'x'` – X marker

```python
plt.plot(x, y, linestyle='--', marker='o')
```

### 7. Fine-Tuning Chart Appearance

Matplotlib offers several ways to customize charts:

```python
plt.plot(x, y, linewidth=2, color='#3498db')
plt.xlabel('Date')
plt.ylabel('Value')
plt.xlim(start_date, end_date)
plt.ylim(0, 100)
```

You can use named colours (e.g., `'red'`, `'blue'`) or HEX colour codes (e.g., `'#3498db'`).

### 8. Using Grid Lines to Identify Seasonality

Use `.grid()` to add grid lines to a chart, making patterns and trends easier to identify.

```python
plt.grid()
```

Grid lines can make recurring patterns in time-series data easier to spot, helping with the identification of potential seasonality.

---

## Quick Reference

| Concept | Example |
|---|---|
| Descriptive statistics | `df.describe()` |
| Resample time-series data | `df.resample('M').mean()` |
| Date-axis locator | `mdates.YearLocator()` |
| Count missing values | `df.isna().values.sum()` |
| Set chart resolution | `plt.figure(dpi=300)` |
| Dashed line | `linestyle='--'` |
| Dash-dot line | `linestyle='-.'` |
| Circle marker | `marker='o'` |
| Triangle marker | `marker='^'` |
| Set line thickness | `linewidth=2` |
| Set axis limits | `plt.xlim()` / `plt.ylim()` |
| Add grid lines | `plt.grid()` |

## Key Takeaway

This lesson focused on improving time-series analysis and data visualization. We learned how to summarize data, adjust time intervals, handle missing values, and customize Matplotlib charts to make trends and seasonal patterns easier to understand.