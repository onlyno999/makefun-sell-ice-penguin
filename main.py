import os

ENTRY = "Your iceberg called, it is melting. Buy my ice, stack it under your feet, and be the only penguin on dry land while your neighbours swim. Free delivery, paid in fish."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY.strip() + "\n")

if __name__ == "__main__":
    main()
