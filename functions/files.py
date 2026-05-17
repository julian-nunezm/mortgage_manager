import csv

def read_csv_as_dict(filepath:str) -> list:
    "Read a csv as a list of Dicts and return this list."
    dict_rows = []
    with open(filepath, mode='r', encoding='utf-8') as file:
        csv_file = csv.DictReader(file)
        for row in csv_file:
            # print(json.dumps(row, indent=4))
            dict_rows.append(row)
    # print(f"Total rows: {len(dict_rows)}")
    return dict_rows[::-1]
