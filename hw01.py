def total_salary(path: str) -> tuple:
    try:
        total_sum = 0
        count = 0
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                try:
                    name, salary_str = line.strip().split(',')
                    total_sum += float(salary_str)
                    count += 1
                except ValueError:
                    print(f"Wrong line: '{line.strip()}'")
                    continue

        if count == 0:
            return 0, 0
        
        average_salary = total_sum / count
        
        return total_sum, average_salary

    except FileNotFoundError:
        print(f"File '{path}' not find.")
        return 0, 0

print(total_salary('salary.txt'))