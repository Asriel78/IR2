import numpy as np
import matplotlib.pyplot as plt


def f(x):
    return np.sqrt(np.exp(np.abs(x - 1))) * (x**2 - 2*x - 3) + 7


def dichotomy(a, b, eps):
    delta = eps / 10
    history = []
    
    while b - a > eps:
        mid = (a + b) / 2
        y = mid - delta
        z = mid + delta
        
        history.append({'a': a, 'b': b, 'mid': mid, 'length': b - a})
        
        if f(y) <= f(z):
            b = z
        else:
            a = y
    
    x_min = (a + b) / 2
    return x_min, f(x_min), history


def get_color(length, L0, n):
    t = np.log2(L0 / length) / (n - 1)
    return (1 - t, t, 0)


a0, b0 = 1, 5
eps = 0.01

x_min, f_min, history = dichotomy(a0, b0, eps)

print(f"Найденный минимум: x = {x_min:.6f}")
print(f"Значение функции: f(x) = {f_min:.6f}")
print(f"Число итераций: {len(history)}")
print(f"Аналитический минимум: x = {-1 + 2*np.sqrt(2):.6f}")

print("\nИстория:")
for i, h in enumerate(history):
    print(f"{i}: [{h['a']:.4f}, {h['b']:.4f}], mid = {h['mid']:.4f}, len = {h['length']:.4f}")

n = len(history)
L0 = history[0]['length']

plt.figure(figsize=(10, 6))
for i, h in enumerate(history):
    plt.scatter(h['mid'], f(h['mid']), color=get_color(h['length'], L0, n), s=80)
plt.xlim(1, 3.5)
plt.ylim(0, 10)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Положение предполагаемого минимума на каждой итерации')
plt.grid(True)
plt.savefig('graph1_extremum_search.png', dpi=150)

plt.figure(figsize=(10, 6))
for i, h in enumerate(history):
    plt.scatter(i, h['length'], color=get_color(h['length'], L0, n), s=80)
plt.xlabel('Номер итерации')
plt.ylabel('Длина интервала')
plt.title('Сужение интервала неопределённости')
plt.grid(True)
plt.savefig('graph2_interval_length.png', dpi=150)

plt.show()
