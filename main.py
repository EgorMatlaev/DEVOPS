# main.py
def greet(name):
    if not name:
        name = "Anonymous"
    print(f"Hello, {name}!")

def main():
    greet("World")

if __name__ == "__main__":
    main()