# main.py

import geometry
import input_handler

def main():
    print("📐 Rectangle Calculator 📐")
    
    length = input_handler.get_float_input("Enter the length of the rectangle: ")
    width = input_handler.get_float_input("Enter the width of the rectangle: ")

    area = geometry.calculate_area(length, width)
    perimeter = geometry.calculate_perimeter(length, width)

    print(f"\n✅ Results:")
    print(f"Area: {area} square units")
    print(f"Perimeter: {perimeter} units")

if __name__ == "__main__":
    main()
