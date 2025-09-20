def obfuscate_data(record):
    obfuscated = record.copy()
    if 'email' in obfuscated:
        obfuscated['email'] = 'hidden@example.com'
    if 'name' in obfuscated:
        obfuscated['name'] = 'Anonymous'
    return obfuscated

if __name__ == "__main__":
    sample = {"name": "Alice", "email": "alice@example.com", "age": 30}
    print(obfuscate_data(sample))