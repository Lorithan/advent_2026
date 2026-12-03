input_file = "./inputs/day1.txt"

inputs = []
with open(input_file, "r") as f:
    inputs = [int(line.strip()) for line in f.readlines() if line.strip()]

if __name__ == "__main__":
    from functools import reduce

    input_counts = [(x, inputs.count(x)) for x in set(inputs)]
    input_counts.sort(key=lambda x: x[1], reverse=True)
    product = reduce(lambda x, y: x * y, [x[0] for x in input_counts[:3]], 1)
    print(f"Top 3 most common numbers: {input_counts[:3]}")
    print(f"Product of the top 3 most common numbers: {product}")