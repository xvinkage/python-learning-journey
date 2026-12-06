# Day 77 – NumPy: Working with Arrays

## Learning Points & Summary

In this lesson, we explored NumPy and how to create, manipulate, and perform mathematical operations on arrays.

### 1. Creating Arrays with `np.array()`

Use `np.array()` to manually create a NumPy array from a Python list.

```python
import numpy as np

my_array = np.array([1, 2, 3, 4, 5])
```

NumPy arrays are useful for numerical calculations and working with larger datasets.

### 2. Generating Arrays

NumPy provides several functions for generating arrays automatically.

**`.arange()`**

Creates an array with evenly spaced values using a specified step.

```python
np.arange(0, 10, 2)
```

Result: `[0, 2, 4, 6, 8]`

**`.random()`**

Generates random numbers.

```python
np.random.random(5)
```

Creates an array containing five random values between 0 and 1.

**`.linspace()`**

Creates an array containing a specified number of evenly spaced values between a starting and ending point.

```python
np.linspace(0, 10, 5)
```

Result: `[0, 2.5, 5, 7.5, 10]`

### 3. Understanding Array Shape and Dimensions

NumPy arrays have properties that help describe their structure.

```python
my_array.shape
my_array.ndim
my_array.size
```

- `.shape` – Returns the size of each dimension.
- `.ndim` – Returns the number of dimensions.
- `.size` – Returns the total number of elements.

For example, a 2D array with 3 rows and 4 columns has a shape of `(3, 4)` and 2 dimensions.

### 4. Slicing and Subsetting Arrays

Access specific elements or sections of an array using indices and slicing.

```python
my_array[0]
my_array[1:4]
```

For a 2D array, use row and column indices:

```python
my_array[0, 1]
my_array[:, 0]
```

- `[0, 1]` – Accesses the element in the first row and second column.
- `[:, 0]` – Selects every row from the first column.

### 5. Mathematical Operations with NumPy

NumPy supports mathematical operations directly on arrays.

**Scalar operations**

A scalar is a single numerical value. NumPy applies the operation to every element in the array.

```python
my_array * 2
my_array + 10
```

**Matrix multiplication**

NumPy supports matrix multiplication using `@` or `np.matmul()`.

```python
matrix_a @ matrix_b
```

Matrix multiplication requires the number of columns in the first matrix to match the number of rows in the second matrix.

### 6. NumPy Broadcasting

Broadcasting allows NumPy to perform operations on arrays with different shapes when their dimensions are compatible.

For example:

```python
array = np.array([1, 2, 3])
array + 10
```

Result: `[11, 12, 13]`

NumPy automatically applies the scalar value to each element.

For arrays with multiple dimensions, broadcasting generally works when corresponding dimensions are equal or one of them is 1.

### 7. Manipulating Images with NumPy

Images can be represented as NumPy arrays, allowing Python to manipulate individual pixels.

- Grayscale images are typically represented as 2D arrays.
- Color images are typically represented as 3D arrays, with dimensions for height, width, and color channels (such as RGB).

```python
image_array = np.array(image)
```

By modifying array values, you can change pixel colors, adjust brightness, or manipulate image sections.

---

## Quick Reference

| Concept | Example |
|---|---|
| Create an array | `np.array([1, 2, 3])` |
| Generate a range | `np.arange(0, 10, 2)` |
| Generate random values | `np.random.random(5)` |
| Generate evenly spaced values | `np.linspace(0, 10, 5)` |
| Check array shape | `array.shape` |
| Check dimensions | `array.ndim` |
| Count elements | `array.size` |
| Access an element | `array[0]` |
| Slice an array | `array[1:4]` |
| Access 2D element | `array[0, 1]` |
| Scalar multiplication | `array * 2` |
| Matrix multiplication | `matrix_a @ matrix_b` |
| Convert image to array | `np.array(image)` |

## Key Takeaway

This lesson introduced NumPy as a powerful tool for numerical computing. We learned how to create arrays, inspect their structure, select specific elements, perform mathematical operations, and use arrays to manipulate images.

NumPy is an important foundation for working with data science, scientific computing, and image processing in Python.