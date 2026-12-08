import argparse

def main():
    ap = argparse.ArgumentParser(prog="obc-python-test")
    ap.add_argument("--version", action="store_true")
    args = ap.parse_args()
    if args.version:
        print("obc-python-test 1.0.0")
    else:
        print("hello from obc python test")

if __name__ == "__main__":
    main()