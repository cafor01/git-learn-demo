def greet(name):
    return f"你好, {name}!"


def farewell(name):
    return f"再见, {name}!"


def shout(name):
    return f"{name.upper()}!!!"


if __name__ == "__main__":
    print(greet("世界"))
    print(farewell("世界"))
