import matplotlib.pyplot as plt

def plot_graph():
    print("=== Построение графика y=x^2 ===")

    x_points = []
    y_points = []

    for x in range(-100, 101):
        x_normalized = x / 10.0
        y = x_normalized ** 2
        x_points.append(x_normalized)
        y_points.append(y)

    plt.figure(figsize=(10, 6))
    plt.plot(x_points, y_points, 'b-', linewidth=2)
    plt.title('График функции y = x²', fontsize=14)
    plt.xlabel('x', fontsize=12)
    plt.ylabel('y', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)

    key_points = [-5, -3, -1, 0, 1, 3, 5]
    for x in key_points:
        y = x ** 2
        plt.plot(x, y, 'ro', markersize=5)
        plt.annotate(f'({x}, {y})', (x, y), xytext=(5, 5),
                     textcoords='offset points', fontsize=8)

    plt.tight_layout()
    plt.show()
    return "График успешно построен!"