def fizzBuzz(n):
    # Write your code here
    for i in range(n + 1, 1):
        if i % 3 == 0:
            if i % 5 == 0:
                print("FizzBuzz")
            else:
                print("Fizz")
            continue
        elif i % 5 == 0:
            print("Buzz")
            continue
        print(i)

if __name__ == '__main__':
    n = 15

    fizzBuzz(n)