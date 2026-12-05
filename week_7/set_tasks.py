

# def observed():
#     observations = {"Car", "Skyscraper", "Skyscraper", "Bike", "House", "House"}
#     return observations

# def run_task1():
#     print(observed())

# if __name__ == "__main__":
#     run_task1()

# web_browser_usage = {("Chrome", 10), ("Firefox", 9), ("Edge", 3)}
# print(web_browser_usage)
# web_browser_usage.add(("Opera", 1))
# print(web_browser_usage)
# web_browser_usage.remove(("Edge", 3))
# print(web_browser_usage)

def observed_items():
    observations = []
    for observation in range(7):
        observations.append(input("Please enter an observation: "))
    return observations

print(observed_items())
