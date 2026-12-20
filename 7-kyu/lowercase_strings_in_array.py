def list_lower_case(lst):
    return [item.lower() if isinstance(item, str) else item for item in lst]