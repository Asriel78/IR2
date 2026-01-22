import numpy as np
import matplotlib.pyplot as plt


def f(x):
    return x * np.cos(x**2 + np.sin(x))


def df_analytical(x):
    return np.cos(x**2 + np.sin(x)) - x * (2*x + np.cos(x)) * np.sin(x**2 + np.sin(x))


def df_right(y, h):
    d = np.zeros(len(y))
    for i in range(len(y) - 1):
        d[i] = (y[i+1] - y[i]) / h
    d[-1] = d[-2]
    return d


def df_left(y, h):
    d = np.zeros(len(y))
    for i in range(1, len(y)):
        d[i] = (y[i] - y[i-1]) / h
    d[0] = d[1]
    return d


def df_central(y, h):
    d = np.zeros(len(y))
    for i in range(1, len(y) - 1):
        d[i] = (y[i+1] - y[i-1]) / (2*h)
    d[0] = (-3*y[0] + 4*y[1] - y[2]) / (2*h)
    d[-1] = (y[-3] - 4*y[-2] + 3*y[-1]) / (2*h)
    return d


a, b = -4, 4
h0 = 0.1

x = np.arange(a, b + h0, h0)
y = f(x)
y_true = df_analytical(x)

y_right = df_right(y, h0)
y_left = df_left(y, h0)
y_central = df_central(y, h0)

x_smooth = np.arange(a, b + h0/100, h0/100)
y_true_smooth = df_analytical(x_smooth)

plt.figure(figsize=(12, 6))
plt.plot(x_smooth, y_true_smooth, 'k-', label='Аналитическая', linewidth=2)
plt.scatter(x, y_right, s=15, label='Правая')
plt.scatter(x, y_left, s=15, label='Левая')
plt.scatter(x, y_central, s=15, label='Центральная')
plt.xlabel('x')
plt.ylabel("f'(x)")
plt.title(f'Производная f(x) = x·cos(x² + sin(x)), h = {h0}')
plt.legend()
plt.grid(True)
plt.savefig('derivatives_h1.png', dpi=150)

h_small = h0 / 16
x_small = np.arange(a, b + h_small, h_small)
y_small = f(x_small)

y_right_small = df_right(y_small, h_small)
y_left_small = df_left(y_small, h_small)
y_central_small = df_central(y_small, h_small)

plt.figure(figsize=(12, 6))
plt.plot(x_smooth, y_true_smooth, 'k-', label='Аналитическая', linewidth=2)
plt.scatter(x_small, y_right_small, s=15, label='Правая')
plt.scatter(x_small, y_left_small, s=15, label='Левая')
plt.scatter(x_small, y_central_small, s=15, label='Центральная')
plt.xlabel('x')
plt.ylabel("f'(x)")
plt.title(f'Производная f(x) = x·cos(x² + sin(x)), h = {h_small}')
plt.legend()
plt.grid(True)
plt.savefig('derivatives_h16.png', dpi=150)

steps = [h0, h0/2, h0/4, h0/8, h0/16]
rmse_right = []
rmse_left = []
rmse_central = []

for h in steps:
    x = np.arange(a, b + h, h)
    y = f(x)
    y_true = df_analytical(x)
    
    rmse_right.append(np.std(df_right(y, h) - y_true))
    rmse_left.append(np.std(df_left(y, h) - y_true))
    rmse_central.append(np.std(df_central(y, h) - y_true))

print("Шаг\t\tПравая\t\tЛевая\t\tЦентральная")
for i, h in enumerate(steps):
    print(f"{h:.5f}\t\t{rmse_right[i]:.6f}\t{rmse_left[i]:.6f}\t{rmse_central[i]:.6f}")

plt.figure(figsize=(10, 6))
shift = 0.03
plt.scatter(np.array(steps) * (1 - shift), rmse_right, s=60, label='Правая', alpha=0.7)
plt.scatter(np.array(steps), rmse_left, s=60, label='Левая', alpha=0.7)
plt.scatter(np.array(steps) * (1 + shift), rmse_central, s=60, label='Центральная', alpha=0.7)
plt.xscale('log')
plt.yscale('log')
plt.xticks(steps, ['h', 'h/2', 'h/4', 'h/8', 'h/16'])
plt.xlabel('Шаг')
plt.ylabel('СКО')
plt.title('Зависимость СКО от величины шага')
plt.legend()
plt.grid(True)
plt.savefig('rmse.png', dpi=150)

plt.show()
