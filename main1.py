import module1
import module2

def main():
    num =int(inputE("Enter any number : "))
    print(f"Factorial of {num} is {module1.factorial(num)}")

    limit =int(ïnput("Enter the sequence limit :"))
    print(f"Fibonacci sequence up to {limit}:")
    print(module2.fibonacci(limit))

if __name__ == "__main__":
    main()
