import math


def giai_pt_bac_2(a: float, b: float, c: float) -> None:
    if a == 0:
        if b == 0:
            if c == 0:
                print("Phuong trinh vo so nghiem.")
            else:
                print("Phuong trinh vo nghiem.")
        else:
            x = -c / b
            print(f"Day la phuong trinh bac nhat, nghiem x = {x}")
        return

    delta = b**2 - 4 * a * c
    if delta < 0:
        print("Phuong trinh vo nghiem (delta < 0).")
    elif delta == 0:
        x = -b / (2 * a)
        print(f"Phuong trinh co nghiem kep: x1 = x2 = {x}")
    else:
        sqrt_delta = math.sqrt(delta)
        x1 = (-b - sqrt_delta) / (2 * a)
        x2 = (-b + sqrt_delta) / (2 * a)
        print("Phuong trinh co 2 nghiem phan biet:")
        print(f"x1 = {x1}")
        print(f"x2 = {x2}")


if __name__ == "__main__":
    try:
        a = float(input("Nhap a: "))
        b = float(input("Nhap b: "))
        c = float(input("Nhap c: "))
        giai_pt_bac_2(a, b, c)
    except ValueError:
        print("Vui long nhap cac he so la so hop le.")
