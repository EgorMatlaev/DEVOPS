# main.py
def greet(name):
    if not name:
        name = "Anonymous"
    print(f"Hello, {name}!")

def goodbye(name):
    print(f"Goodbye, {name}!")

def main():
    greet("World")
    goodbye("World")

if __name__ == "__main__":
    main()