import is_enen
import circle
import temperature
import times

def main():
    is_enen.even(int(input('Введите число, которое хотите проверить на чётность: ')))
    print('')
    circle.radius(int(input('Введите радиус окружности: ')))
    print('')
    temperature.fahr(int(input('Введите температуру в Цельсиях для перевода: ')))
    print('')
    times.sec(input('Введите часы-минуты-секунды: ').split())

if __name__ == "__main__":
    main()