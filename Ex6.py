

items = {
  "pizza": {"cost": 50, "calories": 300},
  "hamburger": {"cost": 40, "calories": 250},
  "hot-dog": {"cost": 30, "calories": 200},
  "pepsi": {"cost": 10, "calories": 100},
  "cola": {"cost": 15, "calories": 220},
  "potato": {"cost": 25, "calories": 350}
}
budget = [100, 150, 200]
def greedy_algorithm(items, budget):
    sorted_items = sorted(items.items(), key=lambda x: x[1]['calories'] / x[1]['cost'], reverse=True)
    
    total_cost = 0
    total_calories = 0
    selected_items = []

    for item, details in sorted_items:
        if total_cost + details['cost'] <= budget:
            selected_items.append(item)
            total_cost += details['cost']
            total_calories += details['calories']

    return selected_items, total_cost, total_calories





def dynamic_programming(items, budget):
    item_list = list(items.items())
    n = len(item_list)
    
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        item_name, details = item_list[i - 1]
        cost = details['cost']
        calories = details['calories']

        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + calories)
            else:
                dp[i][w] = dp[i - 1][w]

    selected_items = []
    w = budget
    
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            item_name, details = item_list[i - 1]
            selected_items.append(item_name)
            w -= details['cost']

    total_cost = sum(items[item]['cost'] for item in selected_items)
    total_calories = sum(items[item]['calories'] for item in selected_items)

    return selected_items, total_cost, total_calories


for b in budget:
    greedy_result = greedy_algorithm(items, b)
    dp_result = dynamic_programming(items, b)

    print(f"Budget: {b}")
    print(f"Greedy Algorithm: Selected Items: {greedy_result[0]}, Total Cost: {greedy_result[1]}, Total Calories: {greedy_result[2]}")
    print(f"Dynamic Programming: Selected Items: {dp_result[0]}, Total Cost: {dp_result[1]}, Total Calories: {dp_result[2]}")
    print()
