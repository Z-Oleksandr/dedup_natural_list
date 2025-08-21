def dedupe_string_list(input_str: str) -> str:
    items = [item.strip() for item in input_str.split(",")]
    
    seen = set()
    deduped = []
    for item in items:
        if item not in seen:
            seen.add(item)
            deduped.append(item)
    
    return ", ".join(deduped)


if __name__ == "__main__":
    input_str = input("Enter a list of strings separated by commas: ")
    result = dedupe_string_list(input_str)
    print("Deduplicated list:", result)
