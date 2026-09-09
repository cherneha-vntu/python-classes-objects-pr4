# Practical Work 4: Simple Classes

This project is a practical work for the "Object-Oriented Programming" course.

## Description

The main objective of this practice is to learn how to create classes and objects in Python, describe classes, and modify their properties and methods.

## Programs Included

### 1. Vehicle Accounting System (`vehicle.py`)
Develops a "Vehicle Accounting System". It defines a `Vehicle` class with a constructor `__init__` accepting `max_speed` and `mileage`. It sets a class attribute `color = "Білий"`. It implements `set_seating_capacity()` to dynamically add a seating capacity property and `display_properties()` to safely print attributes using `hasattr()`. Two `Vehicle` objects with different parameters are instantiated and displayed.

## How to Compile and Run

Ensure you have Python 3 installed on your system. You can run the script directly from the terminal:

```bash
python3 vehicle.py
```

## Example Usage

**Task 1 (`vehicle.py`)**
```text
$ python3 vehicle.py
Характеристики першого автомобіля:
Швидкість: 200 км/год, Пробіг: 50000 км, Колір: Білий
Кількість пасажирських місць: 5
----------------------------------------
Характеристики другого автомобіля:
Швидкість: 180 км/год, Пробіг: 75000 км, Колір: Білий
Кількість пасажирських місць: 4
----------------------------------------
```

![Execution demonstration](screenshot1.png)

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). See the [LICENSE](LICENSE) file for details.
