def observed_items():
    observations = []

    for count in range (7):
        item = input("Please enter an observation:")
        observations.append(item)

    return observations

def run_task2():
    print("Counting observations...")

    data = observed_items()
    result = set()

    print(type(result))
    print(data)

    for item in data:
        count = data.count(item)
        result.add((item, count))
    print(result)

run_task2()


