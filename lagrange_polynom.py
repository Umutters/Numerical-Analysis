def lagrange_polynom(x_points, y_points, x):
    """
    Calculate the Lagrange polynomial at a given point x.

    Parameters:
    x_points (list): List of x coordinates of the data points.
    y_points (list): List of y coordinates of the data points.
    x (float): The x value at which to evaluate the polynomial.

    Returns:
    float: The value of the Lagrange polynomial at x.
    """
    n = len(x_points)
    result = 0.0

    for i in range(n):
        term = y_points[i]
        for j in range(n):
            if j != i:
                term *= (x - x_points[j]) / (x_points[i] - x_points[j])
        result += term

    return result
# Example usage:
x_points = [1, 2, 3]
y_points = [2, 3, 5]
x_value = 2.5
polynomial_value = lagrange_polynom(x_points, y_points, x_value)
print(f"Lagrange polynomial value at x={x_value}: {polynomial_value}")