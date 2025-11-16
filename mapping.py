# input matrix is two rows in first xs in second ys
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def matrix_converter2(matrix):
    x = matrix[:, 0]
    y = matrix[:, 1]
    converted_matrix = [x, y]
    return converted_matrix

def matrix_converter3(matrix):
    x = matrix[:, 0]
    y = matrix[:, 1]
    z = matrix[:, 2]
    converted_matrix = [x, y, z]
    return converted_matrix



def stretch(matrix, a, b):
    mapping_matrix = np.array([
        [a, 0],
        [0, b]
    ])
    new_matrix = mapping_matrix @ matrix

    return new_matrix

def shear(matrix, a, b):
    mapping_matrix = np.array([
        [1, a],
        [b, 1]
    ])
    new_matrix = mapping_matrix @ matrix
    return new_matrix

def reflection(matrix, a, b):
    coeff = 1 / (pow(a,2)+pow(b,2))
    mapping_matrix = np.array([
        [coeff*(pow(a,2) - pow(b,2)), coeff*2*a*b],
        [ coeff*2*a*b, coeff*(pow(b,2) - pow(a,2)),]
    ])

    new_matrix = mapping_matrix @ matrix

    return new_matrix

def rotation(matrix, angle):
    mapping_matrix = np.array([
        [np.cos(angle), -np.sin(angle)],
        [np.sin(angle), np.cos(angle)]
    ])

    new_matrix = mapping_matrix @ matrix

    return new_matrix

def read_off(filename: str):
    """
    Читає файл 3D-моделі у форматі OFF (Object File Format).
    Повертає масив NumPy з координатами вершин та список індексів граней.
    """
    with open(filename, 'r') as f:
        # Перевіряємо, чи перший рядок починається з OFF
        if 'OFF' != f.readline().strip():
            # Якщо заголовок не "OFF", генеруємо помилку
            raise ValueError('Not a valid OFF header')

        # Зчитуємо кількість вершин, граней та ребер
        # (третє значення часто ігнорується, тому використовуємо _)
        try:
            n_verts, n_faces, _ = map(int, f.readline().strip().split())
        except ValueError:
            # Обробка випадку, коли заголовок моделі знаходиться в іншому місці
            # або містить коментарі.
            # Цей блок залишає код простим, як на фото, але може вимагати доопрацювання
            # для реальних файлів з коментарями.
            raise ValueError("Invalid format in header line.")


        # Зчитуємо координати всіх вершин (x, y, z)
        # Кожна вершина зчитується як список float-значень
        verts = [list(map(float, f.readline().strip().split())) for _ in range(n_verts)]

        # Зчитуємо грані:
        # Перше число у рядку - кількість вершин грані (ігноруємо через [1:]),
        # далі йдуть індекси вершин
        faces = [list(map(int, f.readline().strip().split()[1:])) for _ in range(n_faces)]

        # Повертаємо вершини у вигляді масиву NumPy та список граней
        return np.array(verts), faces


def plot_off(vertices, faces):
    # Створюємо вікно та додаємо 3D-координатну систему
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection='3d')

    # Створюємо полігональну сітку з граней (faces) та додаємо її на графік
    print(vertices[0])
    mesh = Poly3DCollection(
        [vertices[face] for face in faces],  # Перетворюємо індекси на фактичні координати вершин
        alpha=0.3,  # Прозорість 0.3
        edgecolor='k'  # Чорні ребра
    )
    ax.add_collection3d(mesh)

    # Додаємо вершини як червоні точки
    # vertices[:, 0] - всі X, vertices[:, 1] - всі Y, vertices[:, 2] - всі Z
    ax.scatter(vertices[:, 0], vertices[:, 1], vertices[:, 2], s=20, c='r', marker='o')

    # Підписуємо осі
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    # Автоматично масштабуємо сцену під модель
    ax.auto_scale_xyz(vertices[:, 0], vertices[:, 1], vertices[:, 2])

    # Показуємо результат
    plt.show()


def rotate_xy(matrix, angle):
    mapping_matrix = np.array([
        [np.cos(angle), -np.sin(angle) , 0],
        [np.sin(angle), np.cos(angle), 0 ],
        [0,0,1]
    ])

    new_matrix = mapping_matrix @ matrix

    return new_matrix

def rotate_yz(matrix, angle):
    mapping_matrix = np.array([
        [1, 0, 0],
        [0, np.cos(angle), -np.sin(angle)],
        [0, np.sin(angle), np.cos(angle)]
    ])

    new_matrix = mapping_matrix @ matrix

    return new_matrix

def rotate_xz(matrix, angle):
    mapping_matrix = np.array([
        [np.cos(angle), 0, -np.sin(angle)],
        [0, 1, 0],
        [np.sin(angle), 0, np.cos(angle)]
    ])

    new_matrix = mapping_matrix @ matrix

    return new_matrix




lynx = np.array([
[209.70, 368.42], [157.63, 332.16], [118.82, 284.21], [80.95, 224.56], [43.08, 244.44], [20.36, 266.67], [-4.26, 293.57], [2.37, 263.16], [-20.36, 292.40], [-39.29, 299.42], [-21.30, 259.65],
[-50.65, 267.84], [-39.29, 242.11], [-55.38, 240.94], [-100.83, 300.58], [-149.11, 345.03], [-172.78, 361.40], [-189.82, 300.58], [-192.66, 225.73], [-181.30, 145.03], [-168.05, 104.09], [-184.14, 66.67],
[-186.98, 31.58], [-183.20, 3.51], [-208.76, -4.68], [-197.40, -29.24], [-182.25, -44.44], [-203.08, -43.27], [-172.78, -92.40], [-131.12, -126.32], [-101.78, -147.37], [-74.32, -163.74], [-110.30, -224.56],
[-143.43, -287.72], [-161.42, -240.94], [-282.60, -221.05], [-388.64, -205.85], [-370.65, -301.75], [-339.41, -397.66], [18.46, -397.66], [345.09, -400.00], [359.29, -378.95], [367.81, -342.69], [346.98, -
362.57], [363.08, -302.92], [357.40, -243.27], [348.88, -266.67], [336.57, -201.17], [290.18, -135.67], [240.00, -118.13], [258.93, -164.91], [257.99, -228.07], [252.31, -271.35], [256.09, -333.33],
[247.57, -359.06], [230.53, -307.60], [194.56, -238.60], [160.47, -181.29], [120.71, -149.71], [165.21, -132.16], [201.18, -100.58], [183.20, -99.42], [221.07, -73.68], [253.25, -24.56], [222.01, -23.39],
[251.36, -1.17], [262.72, 24.56], [234.32, 25.73], [214.44, 42.11], [202.13, 60.82], [220.12, 101.75], [234.32, 160.23], [240.00, 230.41], [232.43, 316.96], [209.70, 368.42]
])


#Task 2
print("=======Task2=======")
plt.figure()
new_lynx = rotation(shear(stretch(matrix_converter2(lynx), 1.5, 0.7), 0.5, 0), 45)
plt.plot(new_lynx[0], new_lynx[1],  color='red', label='New Batman')
plt.title("Transformation1")
print("Transformation 1")
print(new_lynx.T)
plt.show()


plt.figure()
new_lynx1 = rotation(stretch(shear(matrix_converter2(lynx), 0.5, 0), 1.5, 0.7), 45)
plt.plot(new_lynx1[0], new_lynx1[1],  color='green', label='New Batman')
plt.title("Transformation2")
print("Transformation 2")
print(new_lynx1.T)
plt.show()


plt.figure()
new_lynx2 = stretch(shear(rotation(matrix_converter2(lynx), 45), 0.5, 0), 1.5, 0.7)
plt.plot(new_lynx2[0], new_lynx2[1],  color='blue', label='New Batman')
plt.title("Transformation3")
print("Transformation 3")
print(new_lynx2.T)
plt.show()


#Task 4

plt.figure()


off_file = "/Users/darynaburdak/Desktop/programming/Lab1/chair_0890.off"
ver, fac = read_off(off_file)

new_matrix = np.array(rotate_yz(rotate_xy(rotate_xz(matrix_converter3(ver), 45), 45), 45).T.tolist())
print("=====Task4=====")
print(rotate_yz(rotate_xy(rotate_xz(matrix_converter3(ver), 45), 45), 45).T)
plot_off(new_matrix, fac)
