def fahrenheit():
    # convert Celsius to Fahrenheit

    # input
    input_celsius = float(input("Enter your temperature in Celsius: "))

    # process
    output_fahrenheit = (9 / 5) * input_celsius + 32

    # output
    print(
        "{0} converted into Fahrenheit is {1:.2f}".format(
            input_celsius, output_fahrenheit
        )
    )


def main():
    # this function just calls other functions

    # call functions
    fahrenheit()


if __name__ == "__main__":
    main()
