# Day 78 – Data Analysis, Seaborn & Linear Regression

## Learning Points & Summary

In this lesson, we explored data cleaning, filtering, visualization, and linear regression using Pandas, Seaborn, and Scikit-learn.

### 1. Cleaning Data with Nested Loops

Use nested loops to iterate through multiple columns and rows to remove unwanted characters from data.

This is useful when numerical values are stored as strings containing symbols such as `$`, `%`, or commas.

```python
for column in columns:
    for row in range(len(df)):
        # Clean unwanted characters
        pass
```

Nested loops allow you to apply the same cleaning process across multiple columns.

### 2. Filtering DataFrames with Multiple Conditions

Pandas provides `.loc[]` and `.query()` to filter DataFrames based on multiple conditions.

**Using `.loc[]`:**

```python
df.loc[(df['Year'] >= 2000) & (df['Sales'] > 100)]
```

**Using `.query()`:**

```python
df.query('Year >= 2000 and Sales > 100')
```

Both approaches return rows that meet the specified conditions.

**Important:** When using `.loc[]`, use:
- `&` for AND
- `|` for OR
- `~` for NOT

Wrap individual conditions in parentheses when combining them.

### 3. Bubble Charts with Seaborn

Bubble charts use the size of data points to represent an additional variable.

Seaborn's scatter plot function can create bubble charts using the `size` parameter.

```python
import seaborn as sns

sns.scatterplot(
    data=df,
    x='GDP',
    y='Life Expectancy',
    size='Population',
    sizes=(20, 500)
)
```

A bubble chart can display three variables simultaneously:
- X-axis – First variable
- Y-axis – Second variable
- Bubble size – Third variable

### 4. Styling Seaborn Charts

Seaborn provides built-in styles that make charts easier to read and visually appealing.

```python
sns.set_style('darkgrid')
```

Common styles include:
- `'darkgrid'`
- `'whitegrid'`
- `'dark'`
- `'white'`
- `'ticks'`

You can also customize chart appearance using Matplotlib parameters.

```python
import matplotlib.pyplot as plt

plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 12
```

This allows you to adjust chart dimensions, fonts, grid lines, and other visual properties.

### 5. Floor Division to Convert Years into Decades

Floor division (`//`) divides two numbers and rounds the result down to the nearest integer.

It can be used to group years into decades.

```python
decade = year // 10 * 10
```

For example:
- 1985 becomes 1980
- 1997 becomes 1990
- 2024 becomes 2020

This is useful when grouping historical data by decade.

### 6. Linear Regression with Seaborn

Linear regression helps identify relationships and trends between variables.

Seaborn can automatically calculate and display a linear regression line using `regplot()`.

```python
sns.regplot(
    data=df,
    x='GDP',
    y='Life Expectancy'
)
```

The scatter points represent the observed data, while the regression line represents the estimated linear relationship.

### 7. Evaluating Regression Models with R-Squared

R-squared (\(R^2\)) measures how much of the variation in the dependent variable is explained by the regression model.

- **Closer to 1:** The model explains more of the variation.
- **Closer to 0:** The model explains less of the variation.
- **Negative:** The model performs worse than simply predicting the mean of the target values, when evaluated on that dataset.

A higher R-squared generally indicates a better fit, but it does not automatically mean the model is accurate or reliable.

You should also examine the scatter plot, residuals, and whether a linear relationship is appropriate.

### 8. Linear Regression with Scikit-learn

Scikit-learn provides tools for building and evaluating regression models.

```python
from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(X, y)
```

After fitting the model, you can examine its coefficients and intercept.

```python
model.coef_
model.intercept_
```

- `coef_` – The estimated coefficients, representing how the predicted outcome changes with each feature.
- `intercept_` – The predicted outcome when all input features are zero.

You can also calculate the model's R-squared score:

```python
model.score(X, y)
```

This returns the coefficient of determination for the supplied data.

---

## Quick Reference

| Concept | Example |
|---|---|
| Nested loops | `for column in columns:` |
| Filter with `.loc[]` | `df.loc[(condition1) & (condition2)]` |
| Filter with `.query()` | `df.query('Year > 2000')` |
| Seaborn bubble chart | `sns.scatterplot(size='Population')` |
| Set Seaborn style | `sns.set_style('darkgrid')` |
| Matplotlib parameters | `plt.rcParams['figure.figsize']` |
| Floor division | `year // 10 * 10` |
| Seaborn regression | `sns.regplot()` |
| Create regression model | `LinearRegression()` |
| Train regression model | `model.fit(X, y)` |
| Get coefficients | `model.coef_` |
| Get intercept | `model.intercept_` |
| Calculate R-squared | `model.score(X, y)` |

## Key Takeaway

This lesson brought together several important data science skills: cleaning messy datasets, filtering information, creating more informative visualizations, and identifying relationships between variables.

We also took an important step toward machine learning by introducing linear regression with Scikit-learn. This allows us to move beyond simply visualizing data and begin building models that can explain relationships and make predictions.