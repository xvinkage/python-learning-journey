# Day 76 – Data Analysis with Pandas & Plotly

## Learning Points & Summary

In this lesson, we covered how to clean, explore, and visualize data using Pandas and Plotly.

### 1. Random Sampling with `.sample()`

Use `.sample()` to randomly select rows from a DataFrame.

```python
df.sample(n=10)
```

- `n=10` – Returns 10 randomly selected rows.
- `frac=0.2` – Returns a random 20% sample of the DataFrame.
- `random_state=42` – Makes the sample reproducible.

### 2. Finding and Removing Duplicate Entries

Use `.duplicated()` to identify duplicate rows or values.

```python
df.duplicated()
```

This returns a Boolean Series:
- `True` – The row is considered a duplicate.
- `False` – The row is not considered a duplicate.

Use `.drop_duplicates()` to remove duplicate entries.

```python
df.drop_duplicates()
```

You can also check for duplicates based on a specific column:

```python
df.duplicated(subset=['Name'])
df.drop_duplicates(subset=['Name'])
```

**Note:** By default, Pandas keeps the first occurrence and marks or removes subsequent duplicates. You can change this behavior with the `keep` parameter.

### 3. Converting Data Types with `.to_numeric()`

Use `pd.to_numeric()` to convert string or object data into numeric values.

```python
df['Price'] = pd.to_numeric(df['Price'])
```

This is useful when numbers are stored as text rather than as numeric data types.

You can handle values that cannot be converted using `errors='coerce'`:

```python
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
```

Invalid values are converted to `NaN` instead of causing an error.

### 4. Data Visualization with Plotly

Plotly is a Python visualization library that makes it easy to create interactive charts.

Unlike basic static Matplotlib charts, Plotly charts can support features such as hovering over data points, zooming, and panning.

**Pie Chart**

Displays how individual categories contribute to a whole.

```python
import plotly.express as px

fig = px.pie(df, names='Category', values='Sales')
fig.show()
```

**Donut Chart**

A pie chart with a hole in the center.

```python
fig = px.pie(
    df,
    names='Category',
    values='Sales',
    hole=0.4
)
fig.show()
```

**Bar Chart**

Compares values across different categories.

```python
fig = px.bar(df, x='Category', y='Sales')
fig.show()
```

**Box Plot**

Displays the distribution of numerical data, including the median, quartiles, and potential outliers.

```python
fig = px.box(df, y='Sales')
fig.show()
```

**Scatter Plot**

Displays the relationship between two numerical variables.

```python
fig = px.scatter(df, x='Advertising', y='Sales')
fig.show()
```

---

## Quick Reference

| Concept | Example |
|---|---|
| Random sample | `df.sample(n=10)` |
| Random percentage | `df.sample(frac=0.2)` |
| Find duplicates | `df.duplicated()` |
| Remove duplicates | `df.drop_duplicates()` |
| Check specific column | `df.duplicated(subset=['Name'])` |
| Convert to numeric | `pd.to_numeric(df['Price'])` |
| Handle invalid numbers | `pd.to_numeric(df['Price'], errors='coerce')` |
| Plotly pie chart | `px.pie()` |
| Plotly donut chart | `px.pie(hole=0.4)` |
| Plotly bar chart | `px.bar()` |
| Plotly box plot | `px.box()` |
| Plotly scatter plot | `px.scatter()` |

## Key Takeaway

This lesson focused on improving data quality and expanding data visualization skills. We learned how to sample datasets, identify and remove duplicates, convert data types, and use Plotly to create interactive visualizations.