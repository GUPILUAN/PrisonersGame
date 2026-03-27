from Setup import prisoners, boxes, search


def main():
    print("***Start***")
    for p in prisoners:
        print(f'Prisoner "{p._name}" is searching for his number ({p._number})')
        print("*" * 50)
        found: bool = search(boxes, p._number)
        if not found:
            print(f'Prisoner "{p._name}" failed to find his number ({p._number}).')
            print("Prisoners lose :(, all are executed!")
            return
    print("Prisoners won! They are free!")


if __name__ == "__main__":
    main()
